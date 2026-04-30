import streamlit as st

# Must be the first Streamlit command
st.set_page_config(page_title="My Portfolio", page_icon="🎓")

st.title("Welcome to My Portfolio")
st.write("This is the main entry point of my multipage application.")
st.sidebar.success("Select a section above to learn more about me.")