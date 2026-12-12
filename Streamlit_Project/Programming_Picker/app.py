import streamlit as st

st.title("Programming Language Picker App! ")
st.subheader("Welcome to our application!!")
st.text("We see the your fav. programming language.")
st.write("Let get your info first..!")
name = st.text_input("Enter you name: ")
if name:
    st.success(f"welcom {name}.Happy to see you!")
lang = st.selectbox("Select you fav. lang: ",["Python","Java","C++","C","C#"])
if lang:
    st.success(f"Your fav. lang is {lang}.")

