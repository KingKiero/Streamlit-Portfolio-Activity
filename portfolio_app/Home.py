import streamlit as st

# Set page to wide for a "Gallery" feel
st.set_page_config(layout="wide")

st.title("🎨 The Digital Gallery of Kiero")
st.write("---")

col1, col2 = st.columns([1, 2])

with col1:
    # You can add a stylized avatar or art piece here
    st.image("https://via.placeholder.com/300x400.png?text=Artistic+Portrait", 
             caption="Curator: Kiero R. Espinosa")

with col2:
    st.header("The Vision")
    st.info("""
    Architecture meets code. I view software development as a form of 
    digital sculpting—taking raw logic and turning it into meaningful, 
    functional art for the community.
    """)
    
    st.subheader("Current Masterpiece: EcoTrack")
    st.write("A real-time tracking system designed with precision and purpose.")
