from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load('models/decision_tree.pkl')


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    data = pd.DataFrame([{
        'Pclass':    int(request.form['pclass']),
        'Sex':       int(request.form['sex']),
        'Age':       float(request.form['age']),
        'Fare':      float(request.form['fare']),
        'Embarked':  int(request.form['embarked']),
        'Title':     int(request.form['title'])
    }])

    prediction = model.predict(data)[0]

    if prediction >= 0.5:
        result = "🎉 Passenger Survived"
    else:
        result = "❌ Passenger Did Not Survive"

    return render_template('result.html', result=result)


if __name__ == "__main__":
    app.run(debug=True)