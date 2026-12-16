import streamlit as st

st.title("Hello Chai App")
st.subheader("Breawed with streamlit")
st.text("Welcome to your first interactive app")
st.write("Choose your favourate variety of chai")
chai = st.selectbox("Your favourate chai: ",["Masala Chai","Leomn Tea",'Kesar Chai'])
st.write(f"Your choose {chai}. Excellent choise!")
st.success("Your chai has been brewed")