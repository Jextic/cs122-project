import os
import re
import json
import requests
import pandas as pd

static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
os.makedirs(static_dir, exist_ok=True)
data_path = os.path.join(static_dir, "gpu_prices.csv")

GPU_PATH_URLS = {
    "RTX 5090": "rtx-5090",
    "RTX 5080": "rtx-5080",
    "RTX 5070 Ti": "rtx-5070-ti",
    "RTX 5070": "rtx-5070",
    "RTX 4080 Super": "rtx-4080-super",
    "RTX 4070 Ti Super": "rtx-4070-ti-super",
    "RTX 4070": "rtx-4070",
    "RTX 4060 Ti": "rtx-4060-ti",
    "RTX 4060": "rtx-4060",
    "RTX 3080": "rtx-3080",
    "RTX 3070": "rtx-3070",
    "RTX 3060": "rtx-3060",
    "RX 9070 XT": "rx-9070-xt",
    "RX 9070": "rx-9070",
    "RX 9060 XT": "rx-9060-xt",
    "RX 7900 XT": "rx-7900-xt",
    "RX 7800 XT": "rx-7800-xt",
    "RX 7700 XT": "rx-7700-xt",
    "RX 7600": "rx-7600",
    "RX 6700 XT": "rx-6700-xt",
    "Arc B580": "arc-b580",
    "Arc B570": "arc-b570",
    "Arc A770": "arc-a770",
    "Arc A750": "arc-a750",
}


def scrape_real_history(gpu_name, path_url):
    url = f"https://gpupricehistory.com/us/{path_url}"
    records = []

    try:
        response = requests.get(url)
        text = response.text.replace('\\"', '"')
        match = re.search(r'"data":(\[\{"date":"2026-[^\]]+\}\])', text)

        if match:
            data_points = json.loads(match.group(1))
            for entry in data_points:
                date_str = entry["date"][:10]
                if entry["price"].get("min"):
                    records.append({
                        "date": date_str,
                        "gpu_name": gpu_name,
                        "store": "Lowest US Retailer",
                        "price": float(entry["price"]["min"])
                    })
                if entry["price"].get("average"):
                    records.append({
                        "date": date_str,
                        "gpu_name": gpu_name,
                        "store": "Average US Retailer",
                        "price": float(entry["price"]["average"])
                    })
            print(f"[History] {gpu_name}: {len(data_points)} real days scraped")
        else:
            print(f"[History] {gpu_name}: No data found (Status {response.status_code})")
    except Exception as e:
        print(f"[History] Error on {gpu_name}: {e}")
    return records


def main():
    all_rows = []

    for gpu_name, path_url in GPU_PATH_URLS.items():
        all_rows.extend(scrape_real_history(gpu_name, path_url))

    df = pd.DataFrame(all_rows)
    df = df.drop_duplicates(subset=["date", "gpu_name", "store"], keep="last")
    df = df.sort_values(by=["gpu_name", "store", "date"])
    df.to_csv(data_path, index=False)

    print(f"\nSaved {len(df)} total rows for {df['gpu_name'].nunique()} GPUs to {data_path}")

if __name__ == "__main__":
    main()