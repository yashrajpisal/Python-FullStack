import streamlit as st

st.title("Chai Test Poll")

col1 , col2 = st.columns(2)

with col1:
    st.header("Adrak Chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQTl9qvrkl07r9tgCDBMyMtYL_s45Fs0mp8zmbX11nU40iDccbw-3a41WI&s=10",width=200)
    vote1 = st.button("Vote Adrak Chai")
with col2:
    st.header("Masala Chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTSHa4U9_KK3Mm9Nab0joDmbLoP5F3ncCA8JK-qdxGEb5n__YNxUsQhB4G_&s=10",width=200)
    vote2 = st.button("Vote Masala Chai")

if vote2:
    st.success("Thanks for voting Masala Chai")
elif vote1:
    st.success("Thanks for voting Adrak Chai")

name = st.sidebar.text_input("Enter your name: ")
tea = st.sidebar.selectbox("Choose your chai: ",["Masala chai","Adrak chai","Kesar chai"])

st.write(f"Welcome {name} and your {tea} is getting ready")

with st.expander('Show chai Making instructions'):
    st.write("""
    1. Boil Water with tea leaves
    2. Add milk and spices
    3. serve hot
    """)
st.markdown('# Wlcome to chai App')
st.markdown('> Blochquote  <')