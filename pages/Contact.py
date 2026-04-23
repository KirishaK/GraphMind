import streamlit as st

# 1. PAGE CONFIG
st.set_page_config(
    page_title="Contact - GraphMind", 
    page_icon="📞", 
    layout="wide", 
    initial_sidebar_state="collapsed"
)

# 2. LOGIN CHECK
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    try:
        st.switch_page("Home.py") # Redirect to Home if not logged in
    except:
        st.switch_page("pages/Login.py")
    st.stop()

# ==================== UPDATED UI CSS ====================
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
        padding-bottom: 0rem !important;
    }

    /* --- NAVBAR STYLE --- */
    .nav-container {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        padding: 15px 40px;
        margin: 10px 0 40px 0;
        display: flex;
        align-items: center;
        justify-content: space-between;
        border-bottom: 1px solid rgba(0,0,0,0.05);
    }

    .logo-container {
        font-size: 2rem;
        font-weight: 800;
        color: #0284c7;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    div.stButton > button {
        background-color: white !important;
        color: #475569 !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 10px !important;
        padding: 8px 20px !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05) !important;
        transition: all 0.2s ease !important;
    }

    div.stButton > button:hover {
        border-color: #6366f1 !important;
        color: #6366f1 !important;
        transform: translateY(-2px);
    }

    /* --- GIANT DARK/PURPLE SEND MESSAGE BUTTON --- */
    .send-btn-container div.stButton > button {
        background: linear-gradient(45deg, #1e1b4b, #312e81, #6b21a8) !important;
        color: white !important;
        padding: 20px 60px !important;
        border-radius: 15px !important;
        font-size: 22px !important;
        font-weight: 800 !important;
        border: none !important;
        box-shadow: 0 15px 35px rgba(30, 27, 75, 0.4) !important;
        width: 100% !important;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 20px;
    }

    /* --- CONTACT CARD --- */
    .contact-card {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(20px);
        padding: 40px;
        border-radius: 30px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 20px 40px rgba(0,0,0,0.05);
    }

    .contact-header {
        font-size: 3.5rem;
        font-weight: 900;
        color: #1e1b4b;
        margin-bottom: 10px;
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
    if st.button("🏠 Home", key="nav_home"): st.switch_page("Home.py")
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
    if st.button("📞 Contact", key="nav_contact"): st.rerun() 
with col_nav8:
    if st.button("🚪 Logout", key="nav_logout"):
        st.session_state.clear()
        try:
            st.switch_page("Home.py")
        except:
            st.switch_page("pages/Login.py")
st.markdown('</div>', unsafe_allow_html=True)

# 4. PAGE CONTENT
st.markdown('<div class="contact-header">GET IN TOUCH</div>', unsafe_allow_html=True)
st.markdown("<p style='font-size:1.3rem; color:#475569; margin-bottom:40px;'>Have questions? Our team is here to help you navigate your graph data.</p>", unsafe_allow_html=True)

col_form, col_info = st.columns([1.5, 1], gap="large")

with col_form:
    st.markdown('<div class="contact-card">', unsafe_allow_html=True)
    st.subheader("✉️ Send us a Message")
    name = st.text_input("Full Name", placeholder="Enter your name")
    email = st.text_input("Email Address", placeholder="example@mail.com")
    message = st.text_area("Your Message", height=180, placeholder="How can we help you?")
    
    st.markdown('<div class="send-btn-container">', unsafe_allow_html=True)
    if st.button("Send Message", key="send_btn"):
        if name and email and message:
            st.success(f"🚀 Thank you {name}! Your message has been sent successfully.")
            st.balloons()
        else:
            st.error("⚠️ Please fill in all fields before sending.")
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_info:
    st.markdown('<div class="contact-card" style="background: linear-gradient(135deg, #1e1b4b, #312e81); color: white;">', unsafe_allow_html=True)
    st.subheader("📍 Contact Information")
    st.markdown("""
    <div style="margin-top:20px;">
        <p><b>📧 Email:</b><br>nk.graphmind@gmail.com</p>
        <p><b>📍 Office:</b><br>GraphMind AI Lab,<br>Colombo, Sri Lanka</p>
        <p><b>📱 WhatsApp:</b><br>+94 77 123 4567</p>
        <hr style="opacity:0.2;">
        <p><b>🕒 Support Hours:</b><br>Mon - Fri: 9:00 AM - 6:00 PM</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# 5. FINAL UPDATED FOOTER (FULL WIDTH & COMPLETE)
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