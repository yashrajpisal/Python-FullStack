import streamlit as st
import requests

st.title("Live Currency converter")
amount = st.number_input("Enter the amount in INR",min_value=1)

target_currency = st.selectbox("Convert to : ",["USD","EUR","GBP","JPY"])

if st.button("Convert"):
    url = "https://v6.exchangerate-api.com/v6/9221b69ef1bec88c94923a64/latest/INR"
    response = requests.get(url)
    # st.write(response.status_code)
    if response.status_code == 200:
        data = response.json()
        rate = data["conversion_rates"][target_currency]
        converted = rate * amount
        st.success(f"{amount} INR = {converted: .2f}{target_currency}")
    else:
        st.error("Faild to fech data")