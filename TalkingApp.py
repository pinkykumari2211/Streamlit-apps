import streamlit as st
import pyttsx3 

st.title("🗣️ Talking App (Text-to-Speech)")

st.image("https://cdn-icons-png.flaticon.com/512/4712/4712109.png", width=150)

st.write("Type something and I will speak it !!!!!!😊")

text = st.text_area("Enter text here:")

button = st.button("Speak🔊")

if button:
    if text:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()

        st.success("Done Speaking... ✔️")   
    else:
        st.warning("Please enter some text to speak.")
