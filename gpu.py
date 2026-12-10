import os
import pandas as pd

from analysis import get_gpu_data, compute_stats, make_chart

# import the Flask class from the flask module
from flask import Flask

# import the render_template function
from flask import render_template

# import the request function
from flask import request

# create a Flask object called app
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "static", "gpu_prices.csv")


# define a route to the home page
@app.route("/")
@app.route("/home")
def gpu_home():
    df = pd.read_csv(DATA_PATH)
    all_gpus = sorted(df["gpu_name"].unique())
    return render_template("index.html", gpus=all_gpus, brand="ALL", search="")

@app.route("/filter", methods=["GET"])
def filter_gpus():
    df = pd.read_csv(DATA_PATH)
    all_gpus = sorted(df["gpu_name"].unique())
    brand = request.args.get("brand", "ALL")
    search = request.args.get("search", "").strip()

    filtered_gpus = []
    for gpu in all_gpus:
        brand_match = False
        search_match = False

        if brand == "ALL":
            brand_match = True
        elif brand == "NVIDIA" and gpu.startswith("RTX"):
            brand_match = True
        elif brand == "AMD" and gpu.startswith("RX"):
            brand_match = True
        elif brand == "Intel" and gpu.startswith("Arc"):
            brand_match = True

        if search == "" or search.lower() in gpu.lower():
            search_match = True

        if brand_match and search_match:
            filtered_gpus.append(gpu)

    return render_template("index.html", gpus=filtered_gpus, brand=brand, search=search)


@app.route("/chart", methods=["GET"])
def gpu_chart():
    df = pd.read_csv(DATA_PATH)
    all_gpus = sorted(df["gpu_name"].unique())

    selected_gpu = request.args.get("gpu", all_gpus[0])
    days = request.args.get("days", "ALL")

    stores = request.args.getlist("stores")
    if "submitted" not in request.args:
        stores = ["Lowest US Retailer", "Average US Retailer"]
        show_trend = True
    else:
        show_trend = request.args.get("trend") == "on"
        if len(stores) == 0 and not show_trend:
            stores = ["Average US Retailer"]

    filtered_df = get_gpu_data(DATA_PATH, selected_gpu, days, stores)
    stats = compute_stats(filtered_df)

    chart_path = os.path.join(BASE_DIR, "static", "chart.png")
    has_chart = make_chart(filtered_df, selected_gpu, stores, show_trend, chart_path)

    return render_template(
        "chart.html",
        all_gpus=all_gpus,
        selected_gpu=selected_gpu,
        days=days,
        stores=stores,
        show_trend=show_trend,
        stats=stats,
        has_chart=has_chart,
    )

if __name__ == "__main__":
    app.run()
    # app.run(5001)
    # Use this instead if running it normally does not work