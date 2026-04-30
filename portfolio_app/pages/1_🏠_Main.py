import streamlit as st

st.title("Welcome to My Professional Space")
st.header("Hi, I'm [Your Name] 👋")

# Use columns to make it look clean (UI/UX Improvement)
col1, col2 = st.columns([2, 1])

with col1:
    st.write("""
    I am an aspiring **Software Developer** with a passion for building 
    interactive web applications and solving complex problems. 
    Welcome to my digital portfolio!
    """)
    st.button("Download My Resume") # Interactive component

with col2:
    # You can add a placeholder image or your own photo here
    st.image("https://via.placeholder.com/150", caption="That's me!")

st.info("💡 Pro-tip: Navigate through the sidebar to see my skills and projects.")