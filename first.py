import streamlit as st

st.title("My First App")
st.write("Hello, welcome to my first Streamlit app!")


name = st.text_input("Enter your name:")
age = st.slider("Select your age:", 10, 100)

if st.button("Submit"):
    st.write(f"Hello {name}, you are {age} years old!")

import pandas as pd

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
})

st.dataframe(df)

# STUDENT INFO RESULT APP

st.title("Student Result App!!!")

name = st.text_input("Enter your name:")
marks = st.number_input("Enter your marks:")

if st.button("Submit"):
    if marks >= 50:
        st.success(f"{name},Passed!!!!")
    else:
        st.error(f"{name},Failed.......")