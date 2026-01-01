import pickle
import numpy as np

def load_model():
    with open('linear_regression.pkl','rb') as f:
        model=pickle.load(f)
    return model

def predict_insurance(data):
    model=load_model()
    gender=1 if data['gender'].lower() =='male' else 0
    smoker = 1 if data['smoker'].lower() =='yes' else 0
    input_data=np.array([
        int(data['age']),
        gender,
        int(data['bmi']),
        int(data['children']),
        smoker,
        int(data.get("region_northeast",0)),
        int(data.get("region_northwest",0)),
        int(data.get("region_southeast",0)),
        int(data.get("region_southwest",0))
    ]).reshape(1,-1)
    prediction=model.predict(input_data)
    return prediction[0]

if __name__=="__main__":
    
    data = {
        'age': 23,
        'gender': 'male',
        'bmi': 23.18,
        'children': 2,
        'smoker': 'yes',
        'region_northwest': 1,
        'region_northeast': 0,
        'region_southeast': 0,
        'region_southwest': 0
    }
    result = predict_insurance(data)
    print("Predicted Insurance Charges:", result)
