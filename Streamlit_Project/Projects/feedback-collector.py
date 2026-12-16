# import streamlit as st

# st.title("Feedback Collector")

# if "name" not in st.session_state:
#     st.session_state.name = False

# if "message" not in st.session_state:
#     st.session_state.message = False

# username = st.text_input("Enter your username: ")
# if username.strip():
#     st.session_state.name = True

# rating = st.slider("Give Rating: ",1,10,5)
# col1 , col2 = st.columns(2)

# with col1:
#     category = st.selectbox("Select feedback category: ",["- Application/UI",
# "- Performance",
# "- Features",
# "- Customer Support",
# "- Other"])

# with col2:
#     feedback_message = st.text_area("Enter feedback message..",height=50,width=300)
#     if feedback_message.strip():
#         st.session_state.message = True

# col3 , col4 = st.columns(2)
# with col3:
#     if st.button("Submit"):
#         if st.session_state.name and st.session_state.message:
#             st.success("Feeadback submitted successfully!")
#             with st.expander("Feedback :"):
#                 st.write("Username: ",username)
#                 st.write(f"Rating : {rating}/10")
#                 st.write(f"Category : {category}")
#                 st.write(f"Feedback Message :   \n{feedback_message}")
#         else:
#             if not(st.session_state.name):
#                 st.error("Username should not be empty.")
#             elif not(st.session_state.message):
#                 st.error("Feedback Message field not be empty")
# with col4:
#     if st.button("Clear"):
#         st.session_state.name = False
#         st.session_state.message = False
#         st.rerun()
       


import streamlit as st

st.title("Feedback Collector")

# Initialize session state
if "name" not in st.session_state:
    st.session_state.name = False

if "message" not in st.session_state:
    st.session_state.message = False

if "submitted_feedback" not in st.session_state:
    st.session_state.submitted_feedback = None

# Username
username = st.text_input("Enter your username: ", key="username")

if username.strip():
    st.session_state.name = True
else:
    st.session_state.name = False

# Rating
rating = st.slider("Give Rating: ", 1, 10, 5)

def clear_feedback():
    st.session_state.username = ""
    st.session_state.feedback_message = ""

    st.session_state.name = False
    st.session_state.message = False
    st.session_state.submitted_feedback = None


col1, col2 = st.columns(2)

with col1:
    category = st.selectbox(
        "Select feedback category: ",
        [
            "Application/UI",
            "Performance",
            "Features",
            "Customer Support",
            "Other"
        ]
    )

with col2:
    feedback_message = st.text_area(
        "Enter feedback message..",
        height=50,
        key="feedback_message"
    )

    if feedback_message.strip():
        st.session_state.message = True
    else:
        st.session_state.message = False

col3, col4 = st.columns(2)

with col3:
    if st.button("Submit"):

        if st.session_state.name and st.session_state.message:

            st.session_state.submitted_feedback = {
                "Username": username,
                "Rating": rating,
                "Category": category,
                "Feedback": feedback_message
            }

            st.success("Feedback submitted successfully!")

        else:
            if not st.session_state.name:
                st.error("Username should not be empty.")

            if not st.session_state.message:
                st.error("Feedback message should not be empty.")

with col4:
    st.button("Clear",on_click=clear_feedback)

# Display submitted feedback
if st.session_state.submitted_feedback:

    with st.expander("Feedback Details", expanded=True):

        for key, value in st.session_state.submitted_feedback.items():
            st.write(f"{key}: {value}")
