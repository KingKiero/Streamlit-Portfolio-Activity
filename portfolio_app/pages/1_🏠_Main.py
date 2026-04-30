import streamlit as st

# Page configuration for a wide, artistic display
st.set_page_config(page_title="Gallery Main | Kiero", layout="wide")

# Custom CSS for the gallery aesthetic
st.markdown("""
    <style>
    .main { background-color: #0b0d11; }
    h1, h2 { font-family: 'Georgia', serif; color: #f0f2f6; }
    .stAlert { background-color: #1f2937; border: 1px solid #374151; color: #f0f2f6; }
    </style>
    """, unsafe_allow_html=True)

# --- GALLERY HEADER ---
st.title("🖼️ Entrance: The Grand Hall")
st.write("---")

# --- TWO-COLUMN ARTISTIC LAYOUT ---
col_left, col_right = st.columns([1.5, 2], gap="large")

with col_left:
    # This acts as your "Curator's Portrait"
    st.image("https://placehold.co/500x700/1f2937/ffffff?text=Kiero+Espinosa\nDigital+Artist+%26+Dev", 
             caption="Kiero R. Espinosa | BSCS 3C")
    
    st.write("---")
    st.subheader("The Signature")
    st.write("Specializing in **Sustainable Tech** and **Gamified Visuals**.")

with col_right:
    st.header("The Artist's Mission")
    st.markdown("""
    Welcome to my digital exhibit. As a **third-year Computer Science student**, I don't just write code; 
    I sculpt interactive environments. 
    
    My work is a dialogue between **functional logic** and **visual expression**. 
    Whether I am building complex tracking systems or designing game UI, 
    the goal remains the same: to create something beautiful that works.
    """)

    # Featured Exhibit Highlight
    with st.container():
        st.info("### Featured Masterpiece: EcoTrack")
        st.write("""
        EcoTrack represents the pinnacle of my current collection—a real-time waste 
        management solution that proves utility can be artistic.
        """)
        # Display a "Preview" of the art style
        st.image("https://placehold.co/800x300/262730/ffffff?text=EcoTrack+Visual+Concept", 
                 caption="Conceptual Visualization: Garbage Truck Real-time Logistics")

# --- NAVIGATION PLAQUE ---
st.write("---")
st.subheader("Explore the Wings of the Gallery")
nav_col1, nav_col2, nav_col3 = st.columns(3)

with nav_col1:
    st.markdown("#### [The Artist](About)")
    st.caption("Deep dive into my academic journey and inspirations.")

with nav_col2:
    st.markdown("#### [The Palette](Skills)")
    st.caption("A showcase of the technical tools I use to create.")

with nav_col3:
    st.markdown("#### [The Exhibits](Projects)")
    st.caption("Browse my full collection of software projects.")

st.write("---")
st.caption("© 2026 Kiero R. Espinosa | Curated with Python & Streamlit")
