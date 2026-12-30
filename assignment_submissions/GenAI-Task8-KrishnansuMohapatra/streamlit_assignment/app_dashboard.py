import streamlit as st

st.title("Simple Sales Dashboard")
month=st.selectbox("Months",options=["January","February","March","April"])
sales={"January":1200,"February":1500,"March":900,"April":2000}

if(month):
    st.metric(f"Sales for month: {month}", value=sales[month])
st.bar_chart(list(sales.values()))