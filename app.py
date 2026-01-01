from flask import Flask,request, jsonify, render_template,redirect,url_for
from utils import get_prediction_price
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('medical_insurence.html')

@app.route("/predict_charges",methods=['GET','POST'])
def predict_charges():
    try:
        if request.method=='GET':
            data=request.args.get
            print('GET data ====',data)
            age=int(data('age'))
            gender=data('gender')
            bmi=int(data('bmi'))
            children=int(data('children'))
            smoker=data('smoker')
            region=data('region')
            pred_price=get_prediction_price(age,gender,bmi,children,smoker,region)
            return render_template('medical_insurence.html',prediction=pred_price)

        elif request.method=='POST':
            data=request.form.get
            age=int(data('age'))
            gender=data('gender')
            bmi=int(data('bmi'))
            children=int(data('children'))
            smoker=data('smoker')
            region=data('region')
            print('post data ====',data)
            pred_price=get_prediction_price(age,gender,bmi,children,smoker,region)
            return render_template('medical_insurence.html',prediction=pred_price)
            
    except:
        return redirect(url_for('/'))

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000)