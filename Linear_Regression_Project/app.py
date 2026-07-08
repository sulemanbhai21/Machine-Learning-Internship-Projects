from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load(
'models/linear_regression_model.pkl'
)


@app.route('/')
def home():

    return render_template(
        'index.html'
    )


@app.route('/predict', methods=['POST'])
def predict():

    values = [[

float(request.form['tv']),

float(request.form['radio']),

float(request.form['newspaper'])

]]

    

    prediction = model.predict(
        values
    )[0]

    return render_template(
        'result.html',
        result=round(
            prediction,
            2
        )
    )


if __name__ == '__main__':

    app.run(
        debug=True
    )