import streamlit as st
import networkx as nx
from fpdf import FPDF
from datetime import datetime
from processor import visualize_graph_with_path

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Report - GraphMind",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------ LOGIN CHECK ------------------
if not st.session_state.get("logged_in"):
    st.switch_page("pages/Login.py")
    st.stop()

# ------------------ CSS (Upload.py போல exact) ------------------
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

/* FOOTER */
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

# ==================== NAVBAR (Upload.py போல exact) ====================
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
st.title("🧠 GraphMind Report Dashboard")

if "G" not in st.session_state or st.session_state.G is None:
    st.warning("⚠️ Please upload graph first.")
    st.stop()

G = st.session_state.G

# ==================== PDF GENERATOR (Blank Page Fixed) ====================
def generate_pdf_report():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", 20)
    pdf.cell(0, 15, "GraphMind Final Report", ln=1, align="C")
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=1, align="C")
    pdf.ln(20)

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 12, "1. Graph Overview", ln=1)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Nodes  : {G.number_of_nodes()}", ln=1)
    pdf.cell(0, 10, f"Edges  : {G.number_of_edges()}", ln=1)
    pdf.cell(0, 10, f"Type   : {'Directed' if G.is_directed() else 'Undirected'}", ln=1)
    pdf.ln(15)

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 12, "2. Shortest Path Analysis", ln=1)
    pdf.set_font("Arial", size=12)
    if st.session_state.get("analysis_done", False):
        path_str = " -> ".join(map(str, st.session_state.get("last_path", [])))
        pdf.cell(0, 10, f"Algorithm used     : {st.session_state.get('last_algo', 'N/A')}", ln=1)
        pdf.cell(0, 10, f"Optimal path       : {path_str}", ln=1)
        pdf.cell(0, 10, f"Total Cost         : {st.session_state.get('last_cost', 'N/A')}", ln=1)
    else:
        pdf.cell(0, 10, "No shortest path analysis performed yet.", ln=1)
    pdf.ln(15)

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 12, "3. Detailed Metrics", ln=1)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Avg Clustering     : {nx.average_clustering(G):.4f}", ln=1)
    pdf.cell(0, 10, f"Max Degree         : {max(dict(G.degree()).values()) if G.number_of_nodes() > 0 else 0}", ln=1)
    pdf.cell(0, 10, f"Density            : {nx.density(G):.4f}", ln=1)

    pdf.ln(20)
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 10, "Report generated by GraphMind AI - Powered by NK", ln=1, align="C")

    pdf_data = pdf.output(dest='S')
    if isinstance(pdf_data, str):
        pdf_data = pdf_data.encode('latin1')
    return pdf_data

# ==================== DASHBOARD ====================
st.title("📋 Performance Dashboard")

col1, col2, col3, col4 = st.columns(4)
with col1: st.metric("Nodes", G.number_of_nodes())
with col2: st.metric("Edges", G.number_of_edges())
with col3: st.metric("Type", "Directed" if G.is_directed() else "Undirected")
with col4: st.metric("Density", f"{nx.density(G):.4f}")

st.divider()

try:
    pdf_bytes = generate_pdf_report()
    st.download_button(
        label="📥 Download Full PDF Report",
        data=pdf_bytes,
        file_name=f"GraphMind_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
        mime="application/pdf",
        type="primary",
        width="stretch"
    )
except Exception as e:
    st.error(f"PDF Error: {e}")

# ==================== FOOTER (Upload.py போல exact) ====================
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