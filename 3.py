import streamlit as st
st.form("registration form")
st.header("student form")
col1,col2=st.columns(2)
with col1:
    st.write("column1")
    st.text_input("enter the name of the column1")
with col2:
    st.write("column2")
    st.text_input("enter the name of the column2")
st.text_input("enter your email")
st.text_input("enter your password",type="password")
st.text_input("confirm passwors",type="password")
st.radio("select the gender",["male","female","others"])
col1,col2=st.columns(2)
with col1:
    st.write("start date")
    st.date_input(" start date")
with col2:
    st.write("end date")
    st.date_input(" end date")
st.text_area("enter the address")
st.button("submit")