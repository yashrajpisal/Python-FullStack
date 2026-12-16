
"""
1. My aproach:


import streamlit as st
from datetime import date

st.title("Informationn Getter App !")
st.header("Enter you information.")

# experiance = st.text_area("enter your experiance",height=20)\

name1 = st.text_input("Firast Name: ")
name2 = st.text_input("Last Name: ")
age = st.text_input("Age: ")
city = st.text_input("City: ")
phone = st.text_input("Phone Number: ")
email = st.text_input("Email: ")
dob = st.date_input("Date of Birth : ",min_value=date(1900,1,1),max_value=date.today())
gender = st.radio("Gender ",["Male","Female","Other"])
country = st.selectbox("Country: ",["India","USA","Chaina","England"])
profile_description = st.text_area("Enter profile descripton",height=50)

if st.button("Submit"):
    if name1 and name2 and age and city and phone and email:

        st.success(f"Information submitted succesfully !!")
        st.header(f"Welcome {name1} {name2} !")
        st.subheader("Your information :")

        st.container( st.write(f"**First Name:** {name1}"),
                st.write(f"**Last Name:** {name2}"),
                st.write(f"**Age:** {age}"),
                st.write(f"**City:** {city}"),
                st.write(f"**Phone Number:** {phone}"),
                st.write(f"**Email:** {email}"),
                st.write(f"**DOB:** {dob.day}-{dob.strftime("%B")}-{dob.year}"),
                st.write(f"**Gender:** {gender}"),
                st.write(f"**Country:** {country}"),
                st.write(f"**Profile Description:** {profile_description}"),

                width=500,height=600)
        st.write(f"Thanks {name1} {name2} for filling form."),
    else:
        st.error("Please fill in all the required fields.")
"""       
"""
2. ChatGpt aproach:
"""

import streamlit as st
from datetime import date

st.title("Information Getter App!")
st.header("Enter your information.")

# 1. Initialize session state
if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "user_info" not in st.session_state:
    st.session_state.user_info = {}

# 2. Information form
name1 = st.text_input("First Name:", key="first_name")
name2 = st.text_input("Last Name:", key="last_name")
age = st.text_input("Age:", key="age")
city = st.text_input("City:", key="city")
phone = st.text_input("Phone Number:", key="phone")
email = st.text_input("Email:", key="email")

dob = st.date_input(
    "Date of Birth:",
    min_value=date(1900, 1, 1),
    max_value=date.today(),
    key="dob"
)

gender = st.radio(
    "Gender:",
    ["Male", "Female", "Other"],
    key="gender"
)

country = st.selectbox(
    "Country:",
    ["India", "USA", "China", "England"],
    key="country"
)

profile_description = st.text_area(
    "Enter profile description:",
    height=50,
    key="description"
)

# 3. Submit and Reset buttons
col1, col2 = st.columns(2)

with col1:
    submit = st.button("Submit", use_container_width=True)

with col2:
    reset = st.button("Reset", use_container_width=True)

# 4. Submit functionality
if submit:

    if name1 and name2 and age and city and phone and email:

        st.session_state.user_info = {
            "First Name": name1,
            "Last Name": name2,
            "Age": age,
            "City": city,
            "Phone Number": phone,
            "Email": email,
            "DOB": dob.strftime("%d-%B-%Y"),
            "Gender": gender,
            "Country": country,
            "Profile Description": profile_description
        }

        st.session_state.submitted = True

    else:
        st.error("Please fill in all the required fields.")

# 5. Reset functionality
if reset:

    for key in [
        "first_name", "last_name", "age", "city",
        "phone", "email", "dob", "gender",
        "country", "description"
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.submitted = False
    st.session_state.user_info = {}

    st.rerun()

# 6. Display submitted information
if st.session_state.submitted:

    st.success("Information submitted successfully!")

    st.header(
        f"Welcome {st.session_state.user_info['First Name']} "
        f"{st.session_state.user_info['Last Name']}!"
    )

    st.subheader("Your Information:")

    with st.container(width=500, height=600):
        for key, value in st.session_state.user_info.items():
            st.write(f"**{key}:** {value}")

    st.write(
        f"Thanks {st.session_state.user_info['First Name']} "
        f"{st.session_state.user_info['Last Name']} for filling the form."
    )
