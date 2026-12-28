import streamlit as st
st.title("Navbar ")

st.sidebar.title("Menu")

option = st.sidebar.selectbox("Choose", ["Home", "About", "Contact", "Services"])
if option == "Home":
    st.title("Home Page")
    st.write("Welcome to my Streamlit web application!")

    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
            st.metric(label="Total Projects", value="12", delta="+2")
    with col2:
            st.metric(label="Happy Clients", value="50+", delta="+5")
    with col3:
            st.metric(label="Satisfaction Rate", value="98%")
    st.divider()


elif option == "About":
   st.title("About Us")
   st.write("We create clean, interactive web applications using Python and Streamlit.")
   st.divider()
   col1, col2 = st.columns(2)
   with col1:
        st.subheader("Mission")
        st.write("")
   with col2:
        st.subheader("Tech Stack")
        st.markdown("* Python & Streamlit\n* SQL & Data Analytics\n* Web Basics")


elif option == "Contact":
   st.title("Contact Us")
   st.write("Feel free to reach out to us for any inquiries or support.")
   st.divider()
   with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Name")
        email = st.text_input("Email")
        message = st.text_area("Message")
        if st.form_submit_button("Send"):
            if name and email and message:
                st.success(f"Thanks {name}, we received your message!")
            else:
                st.warning("Please fill all fields before submitting.")


elif option == "Services":
    st.title("Our Services")
    st.write("we offer:")
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Data Analytics")
        st.write("Dashboards reporting.")
    with col2:
        st.subheader("Web Apps")
        st.write("Interactive Streamlit tools.")
    with col3:
        st.subheader("Automation")
        st.write("python scripts and workflows.")

