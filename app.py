import streamlit as st
import pickle
import numpy as np

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("Laptop Price Prediction")

st.write("Enter the laptop details below:")

company = st.number_input("Company")
product = st.number_input("Product")
typename = st.number_input("TypeName")
inches = st.number_input("Inches")
screenresolution = st.number_input("ScreenResolution")
cpu = st.number_input("CPU")
ram = st.number_input("RAM")
memory = st.number_input("Memory")
gpu = st.number_input("GPU")
opsys = st.number_input("Operating System")
weight = st.number_input("Weight")

if st.button("Predict Price"):
    features = np.array([[company, product, typename, inches,
                          screenresolution, cpu, ram,
                          memory, gpu, opsys, weight]])

    prediction = model.predict(features)

    st.success(f"Predicted Laptop Price: €{prediction[0]:.2f}")