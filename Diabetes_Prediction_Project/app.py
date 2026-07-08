from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load model
model = joblib.load(
'models/diabetes_model.pkl'
)

# Load scaler
scaler = joblib.load(
'models/scaler.pkl'
)


@app.route('/')
def home():

    return render_template(
        'index.html'
    )


@app.route('/predict', methods=['POST'])
def predict():

    values = [[

float(request.form['preg']),

float(request.form['glucose']),

float(request.form['bp']),

float(request.form['skin']),

float(request.form['insulin']),

float(request.form['bmi']),

float(request.form['dpf']),

float(request.form['age'])

]]

    values = scaler.transform(
        values
    )

    prediction = model.predict(
        values
    )[0]

    result = (
        "Diabetes Detected"
        if prediction == 1
        else
        "No Diabetes"
    )

    return render_template(
        'result.html',
        result=result
    )


if __name__ == '__main__':

    app.run(
        debug=True
    )