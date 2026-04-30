import streamlit as st

st.title("ℹ️ About Me")

# Personalize with your actual background
st.write("""
I am a dedicated **BS in Computer Science** student, currently in my third year (BSCS 3C). 
My academic journey has driven me to explore how technology can solve community-level 
problems, particularly through gamified software and data tracking.
""")

# Create a clean layout for Education and Goals
col1, col2 = st.columns(2)

with col1:
    st.subheader("🎓 Education")
    st.write("- **BS in Computer Science**")
    st.write("  *Current Year: 3rd Year*")
    st.write("- Focus on Software Engineering & Data Analysis")

with col2:
    st.subheader("🎯 Career Goals")
    st.write("- Become a proficient Full-Stack Developer")
    st.write("- Develop sustainable tech for waste management")
    st.write("- Contribute to open-source projects")

st.divider()

# Adding a 'Quick Facts' section for better UI/UX
st.subheader("💡 Quick Facts")
st.markdown("""
* **Current Project:** EcoTrack (Garbage Truck Tracking System)
* **Programming Lead:** Python & Streamlit
* **Hobbies:** MOBA gaming and technical documentation
""")