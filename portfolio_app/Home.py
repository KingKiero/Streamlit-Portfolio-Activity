import streamlit as st

# Set page to wide to showcase art
st.set_page_config(page_title="Kiero's Digital Canvas", page_icon="🎨", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0b0d11; }
    h1 { font-family: 'Georgia', serif; color: #f0f2f6; text-align: center; }
    .stTabs [data-baseweb="tab-list"] { justify-content: center; }
    </style>
    """, unsafe_allow_html=True)

# --- ARTIST HEADER ---
st.title("THE DIGITAL CANVAS OF KIERO")
st.write("---")

# --- MAIN FEATURED PIECE ---
# This is where your best digital art goes
col_hero1, col_hero2, col_hero3 = st.columns([1, 4, 1])
with col_hero2:
    st.subheader("Featured Work: *The Vision*")
    # Replace the URL with your actual art file later!
    st.image("https://placehold.co/1200x600/1f2937/ffffff?text=DISPLAY+YOUR+MAIN+DIGITAL+ART+HERE", 
             use_container_width=True,
             caption="Exhibited by Kiero R. Espinosa [BSCS 3C]")

st.write("---")

# --- ART GALLERY GRID ---
st.header("The Collection")
col_a, col_b, col_c = st.columns(3)

with col_a:
    st.image("https://placehold.co/400x400/262730/ffffff?text=Digital+Art+01")
    st.caption("**EcoTrack UI Concept** - A fusion of utility and aesthetics.")

with col_b:
    st.image("https://placehold.co/400x400/262730/ffffff?text=Digital+Art+02")
    st.caption("**The Palette** - Exploring color theory in software.")

with col_c:
    st.image("https://placehold.co/400x400/262730/ffffff?text=Digital+Art+03")
    st.caption("**Community Flow** - Visualizing waste management data as art.")

# --- CURATOR'S CORNER ---
st.write("---")
with st.container():
    c1, c2 = st.columns([1, 2])
    with c1:
        st.subheader("The Artist")
        st.info("Kiero R. Espinosa | 3rd Year Computer Science")
    with c2:
        st.subheader("The Philosophy")
        st.write("> *Code is just another brush. Software is just another canvas.*")
        st.link_button("View GitHub Canvas", "https://github.com/KingKiero")

st.caption("© 2026 | Built with Streamlit and Creative Logic.")
