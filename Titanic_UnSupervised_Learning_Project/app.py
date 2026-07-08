from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

kmeans = joblib.load('models/kmeans.pkl')


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    sibsp = int(request.form['sibsp'])
    parch = int(request.form['parch'])

    data = pd.DataFrame([{
        'Pclass':     int(request.form['pclass']),
        'Sex':        int(request.form['sex']),
        'Age':        float(request.form['age']),
        'SibSp':      sibsp,
        'Parch':      parch,
        'Fare':       float(request.form['fare']),
        'Embarked':   int(request.form['embarked']),
        'FamilySize': sibsp + parch + 1,
        'Title':      int(request.form['title'])
    }])

    cluster = kmeans.predict(data)[0]

    return render_template('result.html', cluster=cluster)


if __name__ == '__main__':
    app.run(debug=True)