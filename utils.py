import pandas as pd
from pathlib import Path
import pickle
import json
import numpy as np


ROOT = Path(__file__).resolve().parent

with open(ROOT / 'linear_regression.pkl','rb') as f:
    model=pickle.load(f)
    
with open(ROOT / 'proj_data.json','r') as f:
    json_data=json.load(f)

def get_prediction_price(age,gender,bmi,children,smoker,region):
    gender=json_data['Gender'][gender]
    smoker=json_data['Smoker'][smoker]
    region='region_'+region
    region_index=json_data['Column_Names'].index(region)
    # region_index
    test_array=np.zeros([1,model.n_features_in_])
    test_array[0,0]=age
    test_array[0,1]=gender
    test_array[0,2]=bmi
    test_array[0,3]=children
    test_array[0,4]=smoker
    test_array[0,region_index]=1
    ppredicted_charges=model.predict(pd.DataFrame(test_array, columns=json_data['Column_Names']))
    return round(ppredicted_charges[0],2)
if __name__=="__main__":
    print(get_prediction_price(19,'female',27.900,0,'yes','southeast'))