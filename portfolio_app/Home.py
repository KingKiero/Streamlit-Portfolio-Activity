import streamlit as st

# Set page to wide for a "Gallery" feel
st.set_page_config(page_title="The Digital Gallery", page_icon="🎨", layout="wide")

# --- CUSTOM CSS FOR ARTISTIC TOUCH ---
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stHeader {
        font-family: 'Serif';
    }
    </style>
    """, unsafe_base64=True)

# --- HEADER SECTION ---
st.title("🎨 The Digital Gallery of Kiero")
st.write("---")

# --- MAIN CONTENT ---
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    # Stylized Placeholder for your Portrait
    st.image("https://placehold.co/400x500/1f2937/ffffff?text=Kiero+Espinosa\nCurator", 
             caption="Curator: Kiero R. Espinosa [BSCS 3C]")
    
    st.write("---")
    st.subheader("The Palette")
    st.info("Python • Streamlit • Matplotlib • SQL")

with col2:
    st.header("The Vision")
    st.markdown("""
    Architecture meets code. I view software development as a form of 
    **digital sculpting**—taking raw logic and turning it into meaningful, 
    functional art for the community.
    """)
    
    # Using an expander to act like a "Gallery Brochure"
    with st.expander("📖 Curator's Statement"):
        st.write("""
        My work focuses on the intersection of technology and sustainability. 
        Just as an artist chooses their medium, I choose frameworks like **Streamlit** 
        to bring data to life. My current focus is refining **EcoTrack**, 
        a masterpiece of real-time logistics and environmental responsibility.
        """)

    st.write("---")
    st.subheader("Current Exhibit: EcoTrack")
    st.success("📍 Real-time Tracking • ♻️ Waste Management • 🎮 Gamified sorting")
    st.write("A real-time tracking system designed with precision and purpose.")

    # Social Plaques
    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("GitHub Canvas", "https://github.com/KingKiero")
    with c2:
        st.link_button("Artist Profile", "https://facebook.com")
    with c3:
        st.button("Contact Curator")

# --- FOOTER ---
st.write("---")
st.caption("© 2026 Kiero R. Espinosa | Built with passion and Python.")
