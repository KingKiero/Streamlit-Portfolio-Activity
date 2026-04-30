import streamlit as st

st.title("📞 Contact Me")
st.write("I'm always open to discussing new projects, creative ideas, or opportunities to be part of your visions.")

# Creating two columns: one for the form, one for social links
col1, col2 = st.columns(2)

with col1:
    st.subheader("Get in Touch")
    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        message = st.text_area("Message")
        submit_button = st.form_submit_button("Send Message")

        if submit_button:
            if name and email and message:
                st.success(f"Thank you, {name}! Your message has been sent.")
            else:
                st.error("Please fill in all fields.")

with col2:
    st.subheader("Social Links")
    st.write("Connect with me on these platforms:")
    st.markdown("""
    * **GitHub:** [github.com/yourusername](https://github.com/)
    * **Facebook:** [facebook.com/yourprofile](https://facebook.com/)
    * **Email:** yourname@example.com
    """)
    st.info("I usually respond within 24 hours.")