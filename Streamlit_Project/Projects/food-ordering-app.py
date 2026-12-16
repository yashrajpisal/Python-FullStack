# import streamlit as st


# if "food" not in st.session_state:
#     st.session_state.food = False

# if "quantity" not in st.session_state:
#     st.session_state.quantity = 0

# if "total_amount" not in st.session_state:
#     st.session_state.total_amount = 0

# items = {"Pizza": 120,"Burger":199,"Lassi":40,"Maggy":60}
# st.title("Food Ordering App")

# st.subheader("Just Eat Food In Tow Min!!")
# name = st.text_input("Enter your name: ")

# col1 , col2 =  st.columns(2)

# with col1:
#     order = st.selectbox("Select your food: ",items)
#     if order != None:
#         st.session_state.food = True
# with col2:
#     st.session_state.quantity = st.number_input("Quantity:",min_value=0,max_value=10)

# # Display food price
# st.info(f"Price per item: ₹{items[order]}")


# if st.session_state.food and st.button("Buy"):
#     if st.session_state.quantity > 0:
#         st.session_state.total_amount = items[order] * st.session_state.quantity
#         st.write(f"Your order is: {order} with {st.session_state.quantity} items")
#         st.write("Total amount/price: ",st.session_state.total_amount)
#         st.success("Your order are confirmed")
#     else:
#         st.write("Select the quantity more than one.")
# if st.button("Discard"):
#     st.session_state.quantity = 0
#     st.session_state.food = False
#     st.session_state.total_amount = 0
#     st.rerun()


import streamlit as st

# Initialize session state
if "total_amount" not in st.session_state:
    st.session_state.total_amount = 0

if "confirmed" not in st.session_state:
    st.session_state.confirmed = False

# Food menu
items = {
    "Pizza": 120,
    "Burger": 199,
    "Lassi": 40,
    "Maggy": 60
}

st.title("🍔 Food Ordering App")
st.subheader("Just Eat Food In Two Minutes!")

name = st.text_input("Enter your name:")

col1, col2 = st.columns(2)

with col1:
    order = st.selectbox("Select your food:", items.keys())

with col2:
    quantity = st.number_input(
        "Quantity:",
        min_value=0,
        max_value=10,
        step=1
    )

# Display food price
st.info(f"Price per item: ₹{items[order]}")

# Buy button
if st.button("Buy"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif quantity <= 0:
        st.warning("Please select quantity greater than 0.")

    else:
        st.session_state.total_amount = (
            items[order] * quantity
        )

        st.session_state.confirmed = True

# Display confirmation
if st.session_state.confirmed:

    st.success("Your order is confirmed!")

    st.write("Customer:", name)
    st.write("Food:", order)
    st.write("Quantity:", quantity)
    st.write("Total Amount:", f"₹{st.session_state.total_amount}")

# Discard button
if st.button("Discard"):

    st.session_state.total_amount = 0
    st.session_state.confirmed = False

    st.rerun()
