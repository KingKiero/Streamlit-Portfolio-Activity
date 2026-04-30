import streamlit as st

# Set page to wide for a gallery look
st.set_page_config(page_title="The Artist | About", layout="wide")

# Custom CSS for the gallery aesthetic
st.markdown("""
    <style>
    .main { background-color: #0b0d11; }
    h1, h2, h3 { font-family: 'Georgia', serif; color: #f0f2f6; }
    .stMarkdown { font-size: 1.1rem; line-height: 1.6; }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🖌️ Behind the Canvas: The Artist")
st.write("---")

# --- ARTIST BIO SECTION ---
col_art, col_bio = st.columns([1, 1.5], gap="large")

with col_art:
    # A place for a photo or a stylized digital portrait
    st.image("https://placehold.co/500x600/1f2937/ffffff?text=Kiero+at+the+Canvas", 
             caption="Kiero R. Espinosa | Creator & Coder")
    
    # Artistic Quote
    st.markdown("> *'I don't just build apps; I create digital experiences.'*")

with col_bio:
    st.header("The Curator's Story")
    st.write("""
    I am currently a **third-year Computer Science student** in Section **3C**. My journey into 
    the digital realm began not with code, but with a fascination for how visuals 
    can communicate complex ideas. 
    
    As I progressed through my degree, I realized that programming languages like 
    **Python** and **Streamlit** were simply new types of brushes.
    """)
    
    st.subheader("Academic Discipline")
    st.info("""
    - **Current Status:** BSCS 3C (3rd Year)
    - **Specialization:** Creative Computing & Sustainable Systems
    - **Recent Achievement:** Successfully defended **EcoTrack**, a waste management masterpiece.
    """)

    st.subheader("The Artistic Philosophy")
    st.write("""
    My work is driven by the belief that software should be **visually inspiring**. 
    I focus on creating "Art with Purpose"—taking environmental challenges 
    (like trash management) and turning them into gamified, interactive solutions 
    that look as good as they function.
    """)

# --- INTERESTS GRID ---
st.write("---")
st.subheader("What Inspires My Art")
int1, int2, int3 = st.columns(3)

with int1:
    st.write("🎨 **Digital Illustration**")
    st.caption("Exploring character design and environmental storytelling.")

with int2:
    st.write("♻️ **Environmental Tech**")
    st.caption("Using art to promote sustainability in Barangay Cabitan.")

with int3:
    st.write("🎮 **Game Design**")
    st.caption("Merging MOBA-style mechanics with educational software.")

st.write("---")
st.caption("© 2026 Kiero R. Espinosa | BSCS 3C")
