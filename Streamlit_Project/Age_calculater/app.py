import streamlit as st
from datetime import date

st.title("Age Calculator App !")
st.write("First we have to get your basic information !")
name = st.text_input("Enter your name: ")
enter1 = st.button("Enter",key=f"enter_1")
if enter1:
    st.write(f"Welcome to Age Calculator {name} ..")

dob = st.date_input(
    "Enter your Date of Birth: ",
    value=date.today(),
    min_value=date(1900,1,1),
    max_value=date.today()
)
enter2 = st.button("Enter",key=f"enter_2")
if enter2:
    st.write(f"Your date of birth is {dob.day}-{dob.strftime("%b")}-{dob.year}")

age =date.today().year - dob.year
click = st.button("Click here to see your age!!",key="click")
if click:
    st.success(f"Your age is calculated successfully !  \nYour are {age} year old!")


