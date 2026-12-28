import streamlit as st


st.title("Layout Columns Example")


col1, col2, col3 = st.columns(3)


with col1:
   st.image("https://upload.wikimedia.org/wikipedia/commons/1/17/Google-flutter-logo.png", width=100, caption="Flutter Logo")

with col2:
   st.image("https://upload.wikimedia.org/wikipedia/commons/4/4f/TensorFlow_logo.svg", width=100, caption="TensorFlow Logo")
with col3:
   st.image("https://upload.wikimedia.org/wikipedia/commons/0/05/PyTorch_logo_notext.svg", width=100, caption="PyTorch Logo")

