import streamlit as st

st.title("🛠️ Technical Skills")
st.write("A breakdown of my proficiency in various programming languages and tools.")

# Organizing skills into a dictionary for cleaner logic
skills = {
    "Python": 0.9,
    "JavaScript": 0.7,
    "HTML/CSS": 0.8,
    "SQL": 0.6
}

st.subheader("Programming Languages")

# Loop through the dictionary to create progress bars automatically
for skill, level in skills.items():
    st.write(f"**{skill}**")
    st.progress(level)

st.divider()

# Adding a section for Tools (UI Improvement)
st.subheader("Software & Tools")
col1, col2 = st.columns(2)

with col1:
    st.write("- VS Code")
    st.write("- GitHub / Git")
    st.write("- Streamlit")

with col2:
    st.write("- Figma / Canva")
    st.write("- Microsoft Office")
    st.write("- XAMPP")