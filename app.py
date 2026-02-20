import streamlit as st
import pandas as pd
import numpy as np

st.title("My first Streamlit App")
st.write("Hello Students")
st.text("Lets Start")

name = st.text_input("Enter Name:")

if st.button("Greet"):
    st.success(f"Hello,{name}")

df = pd.DataFrame(np.random.randn(10,2),columns=['A','B']) 
st.line_chart(df)   
st.bar_chart(df)

st.sidebar.title("Navigation")
st.image("roheebaby.webp")
st.video("https://www.youtube.com/watch?v=aO5HJG41DGc")

upload_file = st.file_uploader("Upload a CSV",type='csv')
if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)
st.header("This is a header")    
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*,'code,[Link](https://streamlit.io)")
st.code("for i in range(5):print(i)",language="python")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("Select a fruit",["Apple","Banana","Mango"])
st.checkbox("I agrre to the terms and conditions")
st.slider("Select your age", 18,60)
st.multiselect("Select your Hobbies",["Reading","Dancing","Singing","Playing"])
st.button("Submit")

if st.checkbox("show details"):
    st.info("These are the Deatils")

option=st.radio("Choose view",["Show Chart","Show Tables"])

if option == "Show Chart":
    st.write("Chart would appear here")
else:
    st.write("Table would appear here")    

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password",type="password")
    submitted = st.form_submit_button("Login")

if submitted:
    st.success(f"Welcome,{username}!")
        