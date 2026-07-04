import streamlit as st
import numpy as np
import joblib
#uploading the model
model= joblib.load("rf.pkl")
st.title("House Price Prediction")
st.markdown("---")
bedroom= st.number_input("enter the number of bedroom",min_value=0,value=0)
bathroom = st.number_input("Enter the number of bathroom",min_value=0, value=0)
living_area = st.number_input("Enter the living area",min_value=2000, value=2000)
condition_of_house=st.number_input("Condition of house",min_value=0, value=3)
school = st.number_input("School",min_value=0,value=0)

x=[[bedroom,bathroom,living_area,condition_of_house,school]]

pred=st.button("predict")

if pred==True:
    np_array=np.array(x)
    price=int(model.predict(np_array)[0])
    st.write(f"House Price={price}")
else:
    st.write("Please press the button")