import streamlit as st

price=st.number_input(label="Enter the price of the product")
discount=st.slider(label="Discount (%)",min_value=0,max_value=50)
if(st.button(label="Calculate final price")):
    final_price=price-(price*discount/100)
    st.success(body=f"Final Price : {final_price}")
    st.table({
        "Before": [price],
        "After": [final_price],
    })
    