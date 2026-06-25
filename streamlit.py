import streamlit as st
import numpy as np
import pandas as pd 
from sklearn.linear_model import LinearRegression

st.title("Insurance Charge Prediction Website ")
st.write("Enter the details to Predict Insurance Charges ")

age=st.slider('Age',18,100,30)
sex=st.selectbox("Sex",['female','male'])
bmi=st.slider("BMI",10.0,50.0,25.0)
children=st.slider("Number of children",0,10,0)
smoker=st.selectbox("Smoker",['yes','no'])
# region=st.selectbox("Region",['northeast','northwest','southeast','southwest'])

data=pd.read_csv('insurance.csv')
X=data.drop(columns=['charges','region'])
y=data['charges']


X['sex']=X['sex'].map({
    'female':1,
    'male':0
})

X['smoker']=X['smoker'].map({
    'yes':1,
    'no':0
})

model=LinearRegression()
if 'index' in X.columns:
    X = X.drop(columns=['index']) 
model.fit(X,y)

input_data=pd.DataFrame({       
    'age':[age],
    'sex':[1 if sex=='female' else 0],
    'bmi':[bmi],
    'children':[children],
    'smoker':[1 if smoker=='yes' else 0],
    # 'region_northwest':[1 if region== 'northwest' else 0 ],
    # 'region_northeast':[1 if region=='northeast' else 0],
    # 'region_southwest':[1 if region=='southwest' else 0],
    # 'region_southeast':[1 if region=='southeast' else 0]
      
}) 

input_data=input_data[X.columns ]
if st.button("Predict Charges"):
    prediction=model.predict(input_data)[0]
    st.success(f"The total predicted charge is : ${prediction:.2f} ")