import streamlit as st
import pyrebase
import os
import json
import time
import requests
import re  # Add this for regex parsing as fallback

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="GRAPH MIND",
    page_icon="Ⓜ️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS FOR STYLING
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700;800&display=swap');
    [data-testid="stSidebar"], [data-testid="stSidebarNav"] {display: none !important;}
    [data-testid="stHeader"], [data-testid="stToolbar"], footer {display: none !important;}
    
    [data-testid="stAppViewContainer"] {
        background-color: #CBD5E0 !important; 
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
    }
    
    .main .block-container {
        max-width: 1050px !important;
        height: 720px !important;
        padding: 0 !important;
        background-color: #FFFFFF !important;
        border-radius: 40px !important;
        overflow: hidden !important;
        box-shadow: 0 25px 50px rgba(0,0,0,0.15) !important;
        display: flex !important;
        flex-direction: row !important;
        margin: auto !important;
    }
    
    .form-container {
        padding: 40px 60px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        height: 100%;
    }
    
    .image-container {
        background-image: url('https://images.unsplash.com/photo-1522202176988-66273c2fd55f?q=80&w=2671&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        width: 100%;
        height: 690px;
        margin: 15px;
        border-radius: 35px;
    }
    
    h1, h2, h3, p, label { font-family: 'Sora', sans-serif !important; }
    
    .stTextInput input {
        border-radius: 12px !important;
        background-color: #F8FAFC !important;
        border: 1px solid #E2E8F0 !important;
        height: 48px !important;
    }
    
    /* Main SIGN IN Button */
    div.stButton > button:first-child {
        background-color: #FFD966 !important; 
        color: #000000 !important;
        border: none !important;
        border-radius: 15px !important;
        height: 52px !important;
        font-weight: 800 !important;
        width: 100% !important;
    }

    /* Smaller Create Account Button Alignment */
    div[data-testid="column"]:nth-child(2) button {
        background-color: transparent !important;
        color: #4A5568 !important;
        border: 1px solid #CBD5E0 !important;
        height: 35px !important;
        width: auto !important;
        padding: 0 15px !important;
        margin-top: 10px !important;
        font-size: 13px !important;
    }

    a { text-decoration: underline; color: #007BFF; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# 3. FIREBASE CONFIG
firebaseConfig = {
    "apiKey": "AIzaSyDAhyuebe0pGP2Kj3fF_1jvxGBcrsMcYR0",
    "authDomain": "graph-f5d82.firebaseapp.com",
    "databaseURL": "https://graph-f5d82-default-rtdb.firebaseio.com/",
    "projectId": "graph-f5d82",
    "storageBucket": "graph-f5d82.appspot.com",
    "messagingSenderId": "452752919350",
    "appId": "1:452752919350:web:3e018b8d85266c02e28197"
}

if 'firebase' not in st.session_state:
    st.session_state.firebase = pyrebase.initialize_app(firebaseConfig)
    st.session_state.auth = st.session_state.firebase.auth()
    st.session_state.db = st.session_state.firebase.database()

if 'page' not in st.session_state:
    st.session_state.page = "login"

query_params = st.query_params.to_dict()
if 'forgot' in query_params:
    st.session_state.page = "forgot_password"
    del st.query_params['forgot']

if st.session_state.get('logged_in'):
    st.switch_page("main.py")

# 4. LAYOUT
col_form, col_img = st.columns([1, 1.3])

with col_form:
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("<h3 style='color:#4A5568;'>Ⓜ️ GraphMind </h3>", unsafe_allow_html=True)
    
    status_placeholder = st.empty()

    if st.session_state.page == "login":
        st.markdown("<h1 style='font-size: 35px; margin-bottom: 9px;'>Welcome Back</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748B; margin-bottom: 25px;'>Sign in to continue</p>", unsafe_allow_html=True)
        
        email = st.text_input("Email Address", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")

        # Remember Me & Forgot Password Row
        c1, c2 = st.columns([1, 1])
        with c1:
            st.checkbox("Remember me", key="remember")
        with c2:
            st.markdown("<p style='text-align:right; padding-top:5px;'><a href='?forgot=true'>Forgot Password?</a></p>", unsafe_allow_html=True)

        if st.button("SIGN IN", use_container_width=True):
            if email and password:
                try:
                    user = st.session_state.auth.sign_in_with_email_and_password(email, password)
                    st.session_state.logged_in = True
                    status_placeholder.success("✅ Login successful!!")
                    time.sleep(1) 
                    st.switch_page("main.py")
                except Exception:
                    status_placeholder.error("❌ Invalid email or password")
            else:
                status_placeholder.warning("⚠️ Please fill in all fields")

        # --- UPDATED: Don't have an account section ---
        st.markdown("<br>", unsafe_allow_html=True)
        # Using a container and specific column ratio to bring them together
        foot_col1, foot_col2 = st.columns([1.5, 1])
        with foot_col1:
            st.markdown("<p style='margin-top: 18px; color:#64748B; font-size: 14px; text-align: right;'>Don't have an account?</p>", unsafe_allow_html=True)
        with foot_col2:
            if st.button("Create Account"):
                st.session_state.page = "signup"
                st.rerun()

    elif st.session_state.page == "forgot_password":
        st.markdown("<h1 style='font-size: 35px; margin-bottom: 9px;'>Reset Password</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748B; margin-bottom: 25px;'>Enter your email to receive a password reset link.</p>", unsafe_allow_html=True)
        
        reset_email = st.text_input("Email Address", key="reset_email")
        
        if st.button("SEND RESET LINK", use_container_width=True):
            if reset_email:
                try:
                    st.session_state.auth.send_password_reset_email(reset_email)
                    status_placeholder.success("✅ Password reset link sent! Check your email.")
                    time.sleep(1.5)
                    st.session_state.page = "login"
                    st.rerun()
                except Exception as e:
                    status_placeholder.error(f"❌ Failed to send reset link: {str(e)}")
            else:
                status_placeholder.warning("⚠️ Please enter your email")
        
        if st.button("Back to Login"):
            st.session_state.page = "login"
            st.rerun()

    else:
        # SIGNUP PAGE logic remains the same
        st.markdown("<h1>Create Account</h1>", unsafe_allow_html=True)
        name = st.text_input("Full Name", key="signup_name")
        new_email = st.text_input("Email", key="signup_email")
        new_password = st.text_input("Password", type="password", key="signup_password")

        if st.button("CREATE ACCOUNT", use_container_width=True):
            if name and new_email and new_password:
                try:
                    user = st.session_state.auth.create_user_with_email_and_password(new_email, new_password)
                    user_data = {"name": name, "email": new_email}
                    st.session_state.db.child("users").child(user['localId']).set(user_data)
                    status_placeholder.success("✅ Account created! Please log in.")
                    time.sleep(1.5)
                    st.session_state.page = "login"
                    st.rerun()
                except requests.exceptions.HTTPError as e:
                    error_str = str(e)
                    error_message = error_str  # Default to full string
                    
                    # Try JSON parsing first
                    if e.response is not None:
                        try:
                            error_dict = e.response.json()
                            error_message = error_dict.get('error', {}).get('message', error_str)
                        except:
                            pass
                    
                    # Fallback to regex if needed
                    if error_message == error_str:  # If JSON parsing failed
                        message_match = re.search(r'"message":\s*"([^"]+)"', error_str)
                        if message_match:
                            error_message = message_match.group(1)
                    
                    if error_message == "EMAIL_EXISTS":
                        status_placeholder.error("❌ Email already exists. Please use a different email or log in.")
                    else:
                        status_placeholder.error(f"❌ Registration failed: {error_message}")
                except Exception as e:
                    status_placeholder.error(f"❌ Registration failed: {str(e)}")
            else:
                status_placeholder.warning("⚠️ Please fill in all fields")
        
        if st.button("Back to Login"):
            st.session_state.page = "login"
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

with col_img:
    st.markdown('<div class="image-container"></div>', unsafe_allow_html=True)

# 5. INITIALIZE LOCAL STORAGE
if not os.path.exists("users.json"):
    with open("users.json", "w") as f:
        json.dump({}, f)