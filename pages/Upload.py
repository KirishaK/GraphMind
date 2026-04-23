import streamlit as st
from PIL import Image
import tempfile
import os
from processor import create_graph_from_data, calculate_graph_metrics, detect_graph_from_image

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Upload - GraphMind",
    page_icon="📤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------ LOGIN CHECK ------------------
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.switch_page("pages/Login.py")
    st.stop()

# ------------------ CSS ------------------
st.markdown("""
<style>
.stApp {
    background-color: #f8faff;
}

/* NAVBAR */
.nav-container {
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    border-radius: 16px;
    padding: 10px 30px;
    margin: 10px auto 40px auto;
}

/* LOGO */
.logo-container {
    font-size: 2.3rem;
    font-weight: 900;
    background: linear-gradient(90deg, #6b21a8, #a855f7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* RED AI BUTTON */
div.stButton > button[key="ai_detect_btn"] {
    background-color: #dc2626 !important;
    color: white !important;
    font-weight: bold !important;
    border-radius: 12px !important;
    padding: 15px 30px !important;
    border: none !important;
}

div.stButton > button[key="ai_detect_btn"]:hover {
    background-color: #b91c1c !important;
    transform: scale(1.05);
    transition: 0.3s;
}

  .footer-container {
        background-color: #064e3b !important;
        color: #ecfdf5 !important;
        padding: 50px 10% !important;
        margin-top: 80px;
        width: 100vw;
        position: relative; left: 50%; right: 50%;
        margin-left: -50vw; margin-right: -50vw;
    }
    .footer-link {
        color: #ecfdf5 !important; text-decoration: none;
        display: block; margin-bottom: 8px;
        font-size: 0.9rem; opacity: 0.8;
    }
</style>
""", unsafe_allow_html=True)

# 3. NAVBAR
st.markdown('<div class="nav-container">', unsafe_allow_html=True)
col_logo, col_nav1, col_nav2, col_nav3, col_nav4, col_nav5, col_nav6, col_nav7, col_nav8 = st.columns([2.5, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 1])

with col_logo:
    st.markdown('<div class="logo-container">🧠 GraphMind</div>', unsafe_allow_html=True)

with col_nav1:
    if st.button("🏠 Home", key="nav_home"): st.session_state.page = "Home"; st.rerun()
with col_nav2:
    if st.button("ℹ️ About", key="nav_about"): st.switch_page("pages/About.py")
with col_nav3:
    if st.button("📤 Upload", key="nav_upload"): st.switch_page("pages/Upload.py")
with col_nav4:
    if st.button("📊 Analyze", key="nav_analyze"): st.switch_page("pages/Analyze.py")
with col_nav5:
    if st.button("⚖️ Compare", key="nav_compare"): st.switch_page("pages/Compare.py")
with col_nav6:
    if st.button("📋 Report", key="nav_report"): st.switch_page("pages/Report.py")
with col_nav7:
    if st.button("📞 Contact", key="nav_contact"): st.switch_page("pages/Contact.py")
with col_nav8:
    if st.button("🚪 Logout", key="nav_logout"):
        st.session_state.clear()
        st.switch_page("Login.py")
st.markdown('</div>', unsafe_allow_html=True)

# ------------------ PAGE CONTENT ------------------
st.title("📤 Automatic Graph Processor")

tab1, tab2 = st.tabs(["📷 Image Processing", "✏️ Manual View"])

with tab1:
    uploaded_file = st.file_uploader("Upload Graph Image", type=['png','jpg','jpeg'])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, width=600)

        if st.button("🚀 Run AI Detection", key="ai_detect_btn", width="stretch"):
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp:
                image.save(tmp.name)
                tmp_path = tmp.name

            try:
                detected_nodes, detected_edges = detect_graph_from_image(tmp_path)

                st.session_state.graph_data = {
                    "nodes": detected_nodes,
                    "edges": detected_edges
                }

                st.session_state.G = create_graph_from_data(
                    detected_nodes,
                    detected_edges
                )

                st.success("Graph detected successfully!")

            except Exception as e:
                st.error(f"Detection Failed: {e}")

            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)

# ------------------ METRICS ------------------
if st.session_state.get("graph_data"):

    metrics = calculate_graph_metrics(st.session_state.G)

    col1, col2, col3 = st.columns(3)
    col1.metric("Nodes Found", metrics['num_nodes'])
    col2.metric("Edges Found", metrics['num_edges'])
    col3.metric("Density", f"{metrics['density']:.2f}")

    if st.button("Analyze Paths →", type="primary", width="stretch"):
        st.switch_page("pages/Analyze.py")

# ------------------ FOOTER ------------------
st.markdown("""
    <div class="footer-container">
        <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 40px;">
            <div style="flex: 2; min-width: 300px;">
                <div style="font-size: 1.8rem; font-weight: 700; color: #ffffff; margin-bottom: 15px;">🧠 GraphMind AI</div>
                <p style="opacity: 0.8;">Transforming complex connections into insights.</p>
            </div>
            <div style="flex: 1; min-width: 150px;">
                <div style="font-weight: bold; margin-bottom: 20px; color: #ffffff;">Explore</div>
                <a href="/" class="footer-link">Home</a>
                <a href="/Analyze" class="footer-link">Analyze</a>
                <a href="/Compare" class="footer-link">Compare</a>
                <a href="/Report" class="footer-link">Report</a>
            </div>
            <div style="flex: 1; min-width: 150px;">
                <div style="font-weight: bold; margin-bottom: 20px; color: #ffffff;">Company</div>
                <p style="font-size: 0.9rem; opacity: 0.8;">About Us</p>
                <p style="font-size: 0.9rem; opacity: 0.8;">Contact</p>
            </div>
        </div>
        <div style="margin-top: 50px; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 20px; font-size: 0.8rem; opacity: 0.6; display: flex; justify-content: space-between;">
            <span>© GraphMind AI 2026.</span>
            <span>Powered by NK</span>
        </div>
    </div>
""", unsafe_allow_html=True)