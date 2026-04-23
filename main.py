import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(
    page_title="GRAPH MIND", 
    page_icon="🧠", 
    layout="wide", 
    initial_sidebar_state="collapsed"
)

# 2. LOGIN CHECK
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    try:
        st.switch_page("Login.py") 
    except:
        st.switch_page("pages/Login.py")
    st.stop()

if 'first_load' not in st.session_state:
    st.session_state.first_load = True
    st.session_state.page = "Home"
    st.rerun()

# ==================== UPDATED CSS FOR GIANT PURPLE THEME ====================
st.markdown("""
<style>
    .stApp {
        background-color: #f8faff;
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-image: url('https://images.unsplash.com/photo-1627398242454-45a1465c2479?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        opacity: 0.12;
        z-index: -1;
        pointer-events: none;
    }

    [data-testid="stSidebar"] { display: none; }
    
    .block-container { 
        padding-top: 1rem !important; 
        max-width: 95% !important; 
    }

    /* NAVBAR */
    .nav-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border-radius: 16px;
        padding: 10px 30px;
        margin: 10px auto 40px auto;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .logo-container {
        font-size: 2.3rem;
        font-weight: 900;
        background: linear-gradient(90deg, #6b21a8, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* HERO TEXT SECTION */
    .main-heading {
        font-size: 5.5rem;
        color: #1e1b4b; /* Deep Indigo/Purple shade */
        font-weight: 950;
        line-height: 1.0;
        margin-bottom: 25px;
        letter-spacing: -2px;
    }

    .sub-text {
        font-size: 1.7rem;
        color: #334155;
        line-height: 1.5;
        margin-bottom: 50px;
        max-width: 90%;
    }

    /* THE GIANT PURPLE BUTTON */
    div.stButton > button[key="hero_start_btn"] {
        background: linear-gradient(45deg, #6b21a8, #9333ea, #a855f7) !important;
        color: white !important;
        padding: 45px 150px !important; /* MEGA BIG SIZE */
        border-radius: 25px !important;
        font-size: 40px !important; /* MASSIVE FONT */
        font-weight: 900 !important;
        border: none !important;
        box-shadow: 0 25px 65px rgba(107, 33, 168, 0.5) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        text-transform: uppercase;
        letter-spacing: 5px;
        animation: purplePulse 2s infinite;
        width: auto;
    }
    
    @keyframes purplePulse {
        0% { transform: scale(1); box-shadow: 0 25px 65px rgba(107, 33, 168, 0.4); }
        50% { transform: scale(1.06); box-shadow: 0 35px 85px rgba(147, 51, 234, 0.7); }
        100% { transform: scale(1); box-shadow: 0 25px 65px rgba(107, 33, 168, 0.4); }
    }

    div.stButton > button[key="hero_start_btn"]:hover {
        transform: translateY(-15px) scale(1.1) !important;
        filter: brightness(1.2) !important;
        box-shadow: 0 45px 100px rgba(107, 33, 168, 0.8) !important;
        cursor: pointer;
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

# 4. PAGE CONTENT
if st.session_state.page == "Home":
    col_text, col_img = st.columns([1.3, 1], gap="medium")
    
    with col_text:
        st.markdown('<div class="main-heading">AI BASED GRAPH <br>PATH FINDER</div>', unsafe_allow_html=True)
        st.markdown("""
            <div class="sub-text">
                <b>Transform complex graph images into actionable data instantly.</b> Detect nodes and analyze connections with mathematical precision using our state-of-the-art neural engine.
            </div>
        """, unsafe_allow_html=True)
        
        # THE BIG BUTTON
        if st.button("🚀 GET STARTED NOW", key="hero_start_btn"):
            st.switch_page("pages/Upload.py")
            
    with col_img:
        st.image(
            "https://images.unsplash.com/photo-1551288049-bebda4e38f71?ixlib=rb-4.0.3&auto=format&fit=crop&w=2070&q=80",
            use_container_width=True
        )

# 5. FOOTER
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