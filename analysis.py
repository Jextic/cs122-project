import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def get_gpu_data(csv_path, gpu_name, days, stores):
    df = pd.read_csv(csv_path)
    df["date"] = pd.to_datetime(df["date"])

    gpu_df = df[df["gpu_name"] == gpu_name]

    if len(stores) > 0:
        gpu_df = gpu_df[gpu_df["store"].isin(stores)]

    if days != "ALL" and len(gpu_df) > 0:
        latest_date = gpu_df["date"].max()
        cutoff_date = latest_date - pd.Timedelta(days=int(days))
        gpu_df = gpu_df[gpu_df["date"] >= cutoff_date]

    gpu_df = gpu_df.sort_values("date")
    return gpu_df


def compute_stats(gpu_df):
    if len(gpu_df) == 0:
        return None

    lowest_df = gpu_df[gpu_df["store"] == "Lowest US Retailer"]
    if len(lowest_df) == 0:
        lowest_df = gpu_df

    prices = lowest_df["price"].values
    dates = lowest_df["date"].values

    min_price = np.min(prices)
    min_date = str(dates[np.argmin(prices)])[:10]

    max_price = np.max(prices)
    max_date = str(dates[np.argmax(prices)])[:10]

    mean_price = np.mean(prices)
    price_std = np.std(prices)
    latest_price = prices[-1]

    day_nums = np.arange(len(prices))
    if len(prices) > 1:
        p = np.polyfit(day_nums, prices, 1)
        slope_per_day = p[0]
        monthly_change = slope_per_day * 30
    else:
        slope_per_day = 0
        monthly_change = 0

    if monthly_change < -5:
        trend = "Falling"
    elif monthly_change > 5:
        trend = "Rising"
    else:
        trend = "Stable"

    stats = {
        "latest_price": round(latest_price, 2),
        "min_price": round(min_price, 2),
        "min_date": min_date,
        "max_price": round(max_price, 2),
        "max_date": max_date,
        "mean_price": round(mean_price, 2),
        "std_dev": round(price_std, 2),
        "monthly_change": round(monthly_change, 2),
        "trend": trend,
    }
    return stats


def make_chart(gpu_df, gpu_name, stores, show_trend, chart_path):
    if len(gpu_df) == 0:
        return False

    plt.figure(figsize=(10, 5))

    lowest_df = gpu_df[gpu_df["store"] == "Lowest US Retailer"]
    if "Lowest US Retailer" in stores and len(lowest_df) > 0:
        plt.plot(lowest_df["date"], lowest_df["price"], color="skyblue", label="Lowest US Retailer")

        if show_trend and len(lowest_df) > 1:
            x = np.arange(len(lowest_df))
            p = np.polyfit(x, lowest_df["price"].values, 1)
            best_fit = p[0] * x + p[1]
            plt.plot(
                lowest_df["date"],
                best_fit,
                "r--",
                label="Lowest Trend: " + str(round(p[0], 2)) + " $/day",
            )

    avg_df = gpu_df[gpu_df["store"] == "Average US Retailer"]
    if "Average US Retailer" in stores and len(avg_df) > 0:
        plt.plot(avg_df["date"], avg_df["price"], color="palegreen", label="Average US Retailer")

        if show_trend and len(avg_df) > 1:
            x = np.arange(len(avg_df))
            p = np.polyfit(x, avg_df["price"].values, 1)
            best_fit = p[0] * x + p[1]
            plt.plot(
                avg_df["date"],
                best_fit,
                "m--",
                label="Average Trend: " + str(round(p[0], 2)) + " $/day",
            )

    if len(stores) == 0 and show_trend and len(avg_df) > 1:
        x = np.arange(len(avg_df))
        p = np.polyfit(x, avg_df["price"].values, 1)
        best_fit = p[0] * x + p[1]
        plt.plot(
            avg_df["date"],
            best_fit,
            "r--",
            label="Average Trend: " + str(round(p[0], 2)) + " $/day",
        )

    if len(stores) > 0:
        prices = gpu_df["price"].values
        dates = gpu_df["date"].values

        min_idx = np.argmin(prices)
        max_idx = np.argmax(prices)

        plt.plot(dates[min_idx], prices[min_idx], "go", markersize=3)
        plt.plot(dates[max_idx], prices[max_idx], "ro", markersize=3)

        plt.text(
            dates[min_idx],
            prices[min_idx],
            "  ← Lowest: $" + str(round(prices[min_idx], 2)),
            color="green",
            fontweight="bold",
            va="center",
        )
        plt.text(
            dates[max_idx],
            prices[max_idx],
            "Highest: $" + str(round(prices[max_idx], 2)) + "→ ",
            color="red",
            fontweight="bold",
            ha="right",
        )

    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.title(gpu_name + " Price History")
    plt.grid(linestyle="--", linewidth=0.5)
    plt.legend()
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(chart_path)
    plt.close()
    return True