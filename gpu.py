import os
import pandas as pd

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

if __name__ == "__main__":
    app.run()