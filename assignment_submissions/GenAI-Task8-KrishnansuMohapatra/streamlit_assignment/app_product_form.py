import streamlit as st

product_name=st.sidebar.text_input(label="Product Name")
product_category=st.sidebar.selectbox(label="Category",options=["Mobile","TV","Cutlery","Personal Grooming"])
product_price=st.sidebar.number_input(label="Price")
if (st.sidebar.button(label="Add Product")):
    st.success("Product added successfully !")
    st.write(f"Product Name: {product_name} | Category: {product_category} | Price: {product_price}")