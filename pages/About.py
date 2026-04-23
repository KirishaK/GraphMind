import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(
    page_title="About - GraphMind AI", 
    page_icon="🧠", 
    layout="wide", 
    initial_sidebar_state="collapsed"
)

# 2. LOGIN CHECK
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.switch_page("Login.py")
    st.stop()

# ==================== ADVANCED CSS ====================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
    }

    /* Navbar Styling */
    .nav-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 20px;
        padding: 12px 25px;
        margin: 10px auto 35px auto;
        max-width: 1550px;
        position: sticky;
        top: 10px;
        z-index: 1000;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    }

    /* Hero Text Styling */
    .hero-text {
        font-size: 4.5rem;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.1;
        margin-bottom: 30px;
    }
    
    .highlight {
        color: #0099ff;
        background: linear-gradient(90deg, #0099ff, #6366f1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .glass-card {
        background: white;
        border-radius: 30px;
        padding: 55px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
        border-left: 12px solid #0099ff;
    }

    .card-title {
        color: #0099ff;
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 30px;
        letter-spacing: -1px;
    }

    .description-text {
        color: #1e293b;
        font-size: 1.6rem;
        line-height: 1.8;
        font-weight: 500;
    }

    .feature-box {
        background: white;
        padding: 40px;
        border-radius: 24px;
        border-bottom: 6px solid #0099ff;
        box-shadow: 0 10px 25px rgba(0,0,0,0.05);
        height: 100%;
    }

    [data-testid="stSidebar"] { display: none; }
    
    .footer-container {
        background-color: #064e3b !important;
        color: #ecfdf5 !important;
        padding: 60px 10% !important;
        margin-top: 60px;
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

# 3. NAVIGATION BAR (Home, About, Upload, Analyze, Compare, Report, Contact, Logout)
st.markdown('<div class="nav-container">', unsafe_allow_html=True)
cols = st.columns([2.4, 0.7, 0.7, 0.8, 0.8, 0.9, 0.8, 0.8, 0.8])

with cols[0]: st.markdown('<h2 style="margin:0; color:#0099ff; font-weight:800;">🧠 GraphMind</h2>', unsafe_allow_html=True)
with cols[1]: 
    if st.button("🏠 Home", key="nav_home"): st.switch_page("main.py")
with cols[2]: 
    if st.button("ℹ️ About", key="nav_about"): st.rerun()
with cols[3]: 
    if st.button("📤 Upload", key="nav_upload"): st.switch_page("pages/Upload.py")
with cols[4]: 
    if st.button("📊 Analyze", key="nav_analyze"): st.switch_page("pages/Analyze.py")
with cols[5]: 
    if st.button("⚖️ Compare", key="nav_compare"): st.switch_page("pages/Compare.py")
with cols[6]: 
    if st.button("📋 Report", key="nav_report"): st.switch_page("pages/Report.py")
with cols[7]: 
    if st.button("📞 Contact", key="nav_contact"): st.switch_page("pages/Contact.py")
with cols[8]:
    if st.button("🚪 Logout", key="nav_logout"):
        st.session_state.clear()
        st.switch_page("Login.py")
st.markdown('</div>', unsafe_allow_html=True)

# 4. HERO CONTENT
col_left, col_right = st.columns([1.6, 1], gap="large")

with col_left:
    st.markdown('<h1 class="hero-text">Beyond Just <span class="highlight">Images</span></h1>', unsafe_allow_html=True)
    st.markdown("""
        <div class="glass-card">
            <div class="card-title">Visual Recognition & Mathematical Precision</div>
            <p class="description-text">
                GraphMind AI is engineered to turn visual complexity into logical clarity. 
                Our primary mission is <b>Automated Graph Extraction</b>.
            </p>
            <p class="description-text" style="margin-top:20px;">
                By uploading any network diagram or hand-sketched flowchart, our AI 
                processes the pixels to identify every node and connection. 
                The data is then instantly ready for structural analysis and optimization.
            </p>
        </div>
    """, unsafe_allow_html=True)

with col_right:
    # UNIQUE IMAGE FOR ABOUT PAGE (AI/Neural Concept)
    st.image("https://images.unsplash.com/photo-1677442136019-21780ecad995?q=80&w=2000&auto=format&fit=crop", 
             caption="Cognitive Graph Processing", use_container_width=True)

# 5. KEY CAPABILITIES
st.write("###")
f1, f2, f3 = st.columns(3)

with f1:
    st.markdown("""
    <div class="feature-box">
        <h3 style="color:#1e293b;">🖼️ AI Extraction</h3>
        <p style="color:#64748b; font-size:1.25rem; line-height:1.6;">Our engine identifies geometric patterns and connections automatically, turning pixels into mathematical matrices.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class="feature-box">
        <h3 style="color:#1e293b;">⚖️ Comparative Engine</h3>
        <p style="color:#64748b; font-size:1.25rem; line-height:1.6;">Run multiple algorithm simulations simultaneously to find the most efficient network configuration.</p>
    </div>
    """, unsafe_allow_html=True)

with f3:
    st.markdown("""
    <div class="feature-box">
        <h3 style="color:#1e293b;">📋 Smart Reports</h3>
        <p style="color:#64748b; font-size:1.25rem; line-height:1.6;">Instantly generate professional summaries with pathfinding data and high-quality graph exports.</p>
    </div>
    """, unsafe_allow_html=True)

# 6. FOOTER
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