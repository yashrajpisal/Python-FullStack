import streamlit as st

if "result" not in st.session_state:
    st.session_state.result = False

if "total" not in st.session_state:
    st.session_state.total = 0

if "percentage" not in st.session_state:
    st.session_state.percentage = 0.0

st.title("Student Marks Calculator !")
st.subheader("Student have enter there 5 subject marks")
sub1 = st.number_input("Enter your Math marks: ",min_value=0, max_value=100)
sub2 = st.number_input("Enter your English marks: ",min_value=0,max_value=100)
sub3 = st.number_input("Enter your Hishtory marks: ",min_value=0,max_value=100)
sub4 = st.number_input("Enter your Marathi marks: ",min_value=0,max_value=100)
sub5 = st.number_input("Enter your Hindi marks: ",min_value=0,max_value=100)

if st.button("Calculate Percentage"):
    st.session_state.total = sub1+sub2+sub3+sub4+sub5
    st.session_state.percentage = (st.session_state.total/500)*100
    st.session_state.result = True

if st.session_state.result:
    st.divider()
    st.write("Student Result")
    st.success("Total marks: "+ str(st.session_state.total))
    st.success("Percentage : "
            + str(round(st.session_state.percentage,2))
            + "%")

    if st.session_state.percentage >= 35:
        st.success("Result: Pass")
    else:
        st.error("Result: Fail")

if st.button("Reset"):
    st.session_state.result = False
    st.session_state.total = 0
    st.session_state.percentage = 0.0
    st.rerun()