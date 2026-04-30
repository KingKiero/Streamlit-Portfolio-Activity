import streamlit as st

# Page configuration
st.set_page_config(page_title="The Exhibits | Projects", layout="wide")

# Custom CSS for the gallery aesthetic
st.markdown("""
    <style>
    .main { background-color: #0b0d11; }
    h1, h2, h3 { font-family: 'Georgia', serif; color: #f0f2f6; }
    .stCard {
        border-radius: 10px;
        background-color: #1f2937;
        padding: 20px;
        border: 1px solid #374151;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🏛️ The Exhibits: Featured Works")
st.write("Browse through the collection of software solutions where logic meets aesthetic.")
st.write("---")

# --- MAIN EXHIBIT: ECOTRACK ---
st.header("Masterpiece: EcoTrack")
col_img, col_text = st.columns([1.5, 1], gap="large")

with col_img:
    # Main project visual - Replace with a screenshot of your EcoTrack app later!
    st.image("https://placehold.co/800x500/1f2937/ffffff?text=EcoTrack+UI+Masterpiece", 
             caption="Exhibition: Real-Time Garbage Truck Tracking System")

with col_text:
    st.subheader("The Concept")
    st.write("""
    **EcoTrack** is a digital solution designed for Barangay Cabitan to modernize 
    waste management. It bridges the gap between community members and 
    sanitation services through real-time logistics.
    """)
    
    st.info("""
    **Key Features:**
    - 📍 **Real-Time Logistics:** Live tracking of garbage trucks.
    - ♻️ **Sustainability Focus:** Encouraging proper waste disposal.
    - 🏗️ **Architecture:** Built with Python, Streamlit, and real-time data sync.
    """)
    
    st.write("**Curator's Note:** Originally defended in March 2026, this project has been refined to focus on high-precision tracking.")
    st.link_button("View Source Canvas (GitHub)", "https://github.com/KingKiero/EcoTrack")

st.write("---")

# --- SECONDARY EXHIBITS ---
st.header("Supporting Collections")
col1, col2 = st.columns(2)

with col1:
    st.image("https://placehold.co/600x300/262730/ffffff?text=Malupitang+Calculator")
    st.subheader("The Malupitang Calculator")
    st.write("""
    A multi-purpose application developed during 3rd Year (BSCS 3C). 
    This project explores the intersection of high-speed calculation 
    and Streamlit-based UI design.
    """)
    st.caption("Completed: April 2026")

with col2:
    st.image("https://placehold.co/600x300/262730/ffffff?text=Sales+Data+Visualizer")
    st.subheader("Data Art: Sales Analysis")
    st.write("""
    Using Matplotlib to turn raw sales data into meaningful visual art. 
    This exhibit showcases the power of Python in translating numbers 
    into visual insights.
    """)
    st.caption("Completed: March 2026")

st.write("---")
st.caption("© 2026 Kiero R. Espinosa | Project Curator")
