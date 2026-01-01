from flask import Flask,request, jsonify, render_template,redirect,url_for
from src import predict_insurance
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

app=Flask(__name__)

@app.route('/',methods=['GET','POST'])
def home():

    if request.method=='POST':
        data={
            'age':request.form['age'],
            'gender':request.form['gender'],
            'bmi':request.form['bmi'],
            'children':request.form['children'],
            'smoker':request.form['smoker'],
            "region_northeast":1 if request.form['region']=='region_northeast' else 0,
            "region_northwest":1 if request.form['region']=='region_northwest' else 0,
            "region_southeast":1 if request.form['region']=='region_southeast' else 0,
            "region_southwest":1 if request.form['region']=='region_southwest' else 0,
        }

        result = predict_insurance(data)
        return render_template('index.html',prediction=result)
    
    return render_template('index.html',prediction=None)



if __name__=="__main__":
    app.run(debug=True)