import streamlit as st

st.title("Welcome to Streamlit!")
name=st.text_input(label="Enter your name")
if st.button(label="Greet Me"):
    st.write(f"Hello, {name} !")