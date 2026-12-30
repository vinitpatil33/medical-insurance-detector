import math

from flask import Flask, render_template, request
from utils import get_prediction_price

app = Flask(__name__)
TEMPLATE = "medical_insurence.html"


@app.route("/")
def home():
    return render_template(TEMPLATE)


@app.route("/predict_charges", methods=["GET", "POST"])
def predict_charges():
    data = request.form if request.method == "POST" else request.args
    try:
        age = int(data["age"])
        bmi = float(data["bmi"])
        children = int(data["children"])
        if age <= 0 or children < 0 or not math.isfinite(bmi) or bmi <= 0:
            raise ValueError
        price = get_prediction_price(age, data["gender"], bmi, children,
                                     data["smoker"], data["region"])
    except (KeyError, ValueError, OverflowError):
        return render_template(TEMPLATE, error="Check all selections. Enter a positive age and BMI and a nonnegative child count."), 400
    return render_template(TEMPLATE, prediction=price)


if __name__ == "__main__":
    app.run(port=5000)
