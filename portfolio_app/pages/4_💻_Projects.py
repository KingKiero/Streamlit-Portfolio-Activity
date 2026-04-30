import streamlit as st

st.title("💻 My Projects")
st.write("A showcase of my recent work in software development and data analysis.")

# --- Project 1: EcoTrack ---
with st.container():
    st.subheader("🚛 EcoTrack: Garbage Truck Tracking System")
    col1, col2 = st.columns([2, 1])
    with col1:
        st.write("""
        Developed for Barangay Cabitan, this application focuses on real-time 
        tracking of garbage trucks to improve community waste management. 
        It integrates tracking features and interactive elements to keep 
        citizens informed.
        """)
        st.write("**Tech Stack:** Python, Streamlit, Real-time APIs")
    with col2:
        st.success("Thesis Project - Successfully Defended")

st.divider()

# --- Project 2: Calculator App ---
with st.container():
    st.subheader("🧮 Malupitang Calculator")
    col3, col4 = st.columns([2, 1])
    with col3:
        st.write("""
        A multi-purpose calculator application built using Streamlit. 
        This project focuses on providing a clean, responsive interface 
        for performing various mathematical and data calculations.
        """)
        st.write("**Tech Stack:** Streamlit, Python")
    with col4:
        if st.button("View Source Code (Demo)"):
            st.info("Check my GitHub repository for the full source!")

st.divider()

# --- Project 3: Sales Analysis Tool ---
with st.container():
    st.subheader("📈 Sales Data Visualization")
    st.write("""
    A data analysis tool that uses Matplotlib to generate visualizations 
    from sales records, helping businesses track performance trends.
    """)
    st.write("**Tech Stack:** Python, Matplotlib, Pandas")