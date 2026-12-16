import streamlit as st
from datetime import date

st.title("Chai Maker App")

if st.button("Make Chai"):
    st.success("Your chai is being brewed")

add_masala = st.checkbox("Add masala")

if add_masala:
    st.write("Masla added tp your chai")

tea_type = st.radio("Pick your chai base: ",["Milk","water","Almond milk"])
st.write(f"Selected base is {tea_type}")
flavour = st.selectbox("Choose flavour: ",["Adrak","Kesar","Tulsi"])

st.write(f"Selected flavore is {flavour}")

sugar = st.slider("Suger level: ",0,5,2)
st.write(f"selected suger level is {sugar}")



cups = st.number_input("How many cups:",min_value=1,max_value=10,step=1)

st.write(f"Selected cups {cups}")

name = st.text_input("Enter your name: ")
if name:
    st.write(f"Hello {name}")
dob = st.date_input("Enter your dob: ")
st.write(f"Youre birth datew is {dob}")
today = date.today()
date_range  = st.date_input(
    "Select your date of birth",
    value=None,
    min_value=date(1900,1,1),
    max_value=today
)
if date_range:
    st.write(f"Your date of birth : {date_range}")