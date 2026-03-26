import streamlit as st
import time
import pandas as pd


st.title("Hello Streamlit!")
st.write("BIO")
st.text_input("Enter your first name")
st.text_input("Enter your last name")
st.slider("Enter age")
st.number_input("Enter phone number")
st.text_area("Enter address")
st.checkbox("I agree")
options=st.selectbox("select an option",["option 1","option 2","option 3"])
st.write("You selected:",options)
st.radio("select your gender",["male","female","other"])
st.sidebar.title("Welcome")
st.sidebar.write("This is sidebar")
st.sidebar.text_input("enter your email")
st.sidebar.selectbox("select your country",["India","USA","UK","Other"])
st.image("image.jpg",caption="my image", width=300)
st.sidebar.slider("select your rating",0,5)
col1, col2 = st.columns(2)

with col1:
    st.write("Column 1")
    col1.text_input("Enter your name in column1")

with col2:
    st.write("Column 2")
    col2.text_input("Enter your name in column2")

st.text_input("Enter your password",type="password")
st.button("submit")
st.number_input("enter your age",min_value=0,max_value=120,step=1)
st.write("[google](https://www.google.com)")
st.date_input("select a date")
st.time_input("select a time")
st.color_picker("select a color")
st.file_uploader("select folder")
st.write([1,2,3])
st.latex(r"E = mc^2")
progress_bar = st.progress(50)
st.header("progress bar")
time.sleep(5)
st.write("Hello World")
st.write("progress completed")
st.balloons()
st.snow()
st.subheader("Spinner")
with st.spinner("Waiting..."):
    time.sleep(10)
    st.write("Process completed!")
df = pd.read_csv("test.csv")
st.dataframe(df.head())