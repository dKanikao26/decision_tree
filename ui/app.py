import streamlit as st
import requests

st.title('Drug Prediction App')

# Input form
age = st.number_input('Age', min_value=1, max_value=99, value=35)
na_to_k = st.number_input('Na_to_K', min_value=0.0, max_value=100.0, value=15.0)
sex = st.selectbox('Sex', ['M', 'F'])
bp = st.selectbox('BP', ['HIGH', 'LOW', 'NORMAL'])
cholesterol = st.selectbox('Cholesterol', ['HIGH', 'NORMAL'])

if st.button('Predict Drug'):
    # Prepare payload
    payload = {
        'Age': age,
        'Na_to_K': na_to_k,
        'sex': sex,
        'BP': bp,
        'cholesterol': cholesterol
    }
    # Send POST request to FastAPI
    response = requests.post('http://127.0.0.1:8000/predict', json=payload)
    if response.status_code == 200:
        pred = response.json()['prediction']
        st.success(f'Predicted Drug: {pred}')
    else:
        st.error('Error: Could not get prediction from API')
