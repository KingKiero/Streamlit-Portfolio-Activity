import streamlit as st

# Page configuration
st.set_page_config(page_title="The Palette | Skills", layout="wide")

# Custom CSS for the gallery aesthetic
st.markdown("""
    <style>
    .main { background-color: #0b0d11; }
    h1, h2, h3 { font-family: 'Georgia', serif; color: #f0f2f6; }
    /* Styling the progress bars to look more like paint strokes */
    .stProgress > div > div > div > div { background-image: linear-gradient(to right, #4facfe 0%, #00f2fe 100%); }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🎨 The Technical Palette")
st.write("Every masterpiece requires the right tools. Here is the medium I use to bring logic to life.")
st.write("---")

# --- SKILLS COLUMNS ---
col_medium, col_tools = st.columns(2, gap="large")

with col_medium:
    st.header("The Primary Mediums")
    st.write("These are the core languages I use to 'sketch' my software.")
    
    # Using progress bars to show proficiency
    st.write("**Python (Main Brush)**")
    st.progress(85)
    st.caption("Used for data analysis, EcoTrack logistics, and Streamlit development.")
    
    st.write("**SQL (The Ink)**")
    st.progress(70)
    st.caption("Managing the data structures and community databases.")
    
    st.write("**Java & C++ (The Sketching Pencil)**")
    st.progress(60)
    st.caption("Foundational logic used in my early academic years at BSCS 3C.")

with col_tools:
    st.header("The Artisan's Toolkit")
    st.write("Frameworks and libraries that add 'color' and functionality.")
    
    # Using info and success boxes for a clean UI
    st.info("**Streamlit** - My favorite framework for rapid digital exhibition.")
    st.success("**Matplotlib & Seaborn** - For creating data-driven art and visualizations.")
    st.warning("**Git & GitHub** - Where my entire collection is archived and synced.")
    st.error("**VS Code** - My digital studio of choice.")

# --- SPECIALIZED TECHNIQUES ---
st.write("---")
st.subheader("Specialized Techniques")
t1, t2, t3, t4 = st.columns(4)

with t1:
    st.metric(label="Art Focus", value="UI/UX")
    st.caption("Crafting intuitive user interfaces.")

with t2:
    st.metric(label="Logic Focus", value="Real-time")
    st.caption("Perfected in the EcoTrack tracking system.")

with t3:
    st.metric(label="Theory Focus", value="Gamification")
    st.caption("Merging game mechanics with utility.")

with t4:
    st.metric(label="Domain Focus", value="Eco-Tech")
    st.caption("Sustainability through technology.")

st.write("---")
st.caption("© 2026 Kiero R. Espinosa | Technical Curator")
