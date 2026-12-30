# Medical insurance charge estimator

This Flask demo uses a linear regression model to estimate charges from age, gender, BMI, number of children, smoking status and region. The estimate is in the training data’s units. It is an educational example and should not be used for insurance quotes or medical decisions.

## Run locally

Use Python 3.11 or 3.12 in a virtual environment. From the repository root, run

```sh
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and try age 19, female, BMI 27.9, zero children, smoker and southeast. The form posts to `/predict_charges`. Invalid entries return HTTP 400. Use fictional data.

## Model files

`utils.py` reads the category mappings from `proj_data.json` and loads `linear_regression.pkl` with the training version of scikit-learn. Only load trusted pickle files because they can execute code. The notebook is optional for running the app.

## Request flow

```mermaid
flowchart LR
    A[HTML form] --> B[Flask validation]
    B -->|Valid| C[Encode features with proj_data.json]
    C --> D[Linear regression]
    D --> E[Estimated charges]
    B -->|Invalid| F[HTTP 400]
```

Run `python -m unittest` to check decimal BMI handling and invalid inputs.
