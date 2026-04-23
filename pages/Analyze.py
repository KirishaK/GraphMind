import streamlit as st
import networkx as nx
from processor import shortest_path, auto_select_algorithm, visualize_graph_with_path

st.set_page_config(page_title="Analyze - GraphMind", layout="wide")

# ====================== CLEAN CSS ======================
st.markdown("""
<style>
    .stApp { background-color: #f8faff; }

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

    div.stButton > button[key="find_path_btn"],
    div.stButton > button[key="calc_metrics_btn"] {
        background-color: #ef4444 !important;
        color: white !important;
        font-weight: bold !important;
        border-radius: 12px !important;
        padding: 14px 28px !important;
        box-shadow: 0 4px 15px rgba(239,68,68,0.3) !important;
    }

    div.stButton > button[key="find_path_btn"]:hover,
    div.stButton > button[key="calc_metrics_btn"]:hover {
        background-color: #dc2626 !important;
        transform: translateY(-2px);
    }

    .blue-banner {
        background-color: #e0f7fa;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #00b4d8;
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

# ====================== SESSION CHECK ======================
if "G" not in st.session_state or st.session_state.G is None:
    st.warning("📤 First upload & detect graph in Upload page.")
    st.stop()

G = st.session_state.G

if G.number_of_nodes() == 0:
    st.error("❌ No nodes detected. Please upload a clearer graph image.")
    st.stop()

# ====================== NAVBAR ======================
st.markdown('<div class="nav-container">', unsafe_allow_html=True)
col_logo, col_nav1, col_nav2, col_nav3, col_nav4, col_nav5, col_nav6, col_nav7, col_nav8 = st.columns([2.5, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 1])

with col_logo: st.markdown('<div class="logo-container">🧠 GraphMind</div>', unsafe_allow_html=True)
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

# ====================== PAGE CONTENT ======================
st.markdown(
    '<h2 style="display:flex; align-items:center; gap:12px; margin: 30px 0 20px;"><span style="font-size:2.6rem; color:#3b82f6;">🔍</span> FIND SHORTEST PATH</h2>',
    unsafe_allow_html=True
)

col_s, col_d = st.columns(2)
nodes = list(G.nodes())

with col_s:
    source = st.selectbox("Source Node", nodes, key="src")
with col_d:
    target = st.selectbox("Destination Node", nodes, key="tgt")

st.write("**Select Algorithm Mode**")
mode = st.radio(
    "Select Algorithm Mode",
    ["Auto select (Recommended)", "Manual Selection"],
    horizontal=True,
    label_visibility="collapsed"
)

if mode == "Auto select (Recommended)":
    algo_key, _ = auto_select_algorithm(G)
    display_algo = "Dijkstra" if algo_key == "dijkstra" else "Bellman-Ford"
    st.markdown(f"""
    <div class="blue-banner">
        <strong>Auto-selected:</strong> {display_algo}
    </div>
    """, unsafe_allow_html=True)
else:
    algo_choice = st.selectbox("Choose Algorithm", ["Dijkstra", "Bellman-Ford"])
    algo_key = "dijkstra" if algo_choice == "Dijkstra" else "bellman_ford"

# ===== FIND PATH BUTTON =====
if st.button("Find Shortest Path", key="find_path_btn"):
    path = shortest_path(G, source, target, algo_key)

    if path:
        cost = sum(G[path[i]][path[i+1]]['weight'] for i in range(len(path)-1)) if len(path) > 1 else 0

        st.success("✅ Path Found")
        st.write("**Path:**", " ➝ ".join(map(str, path)))
        st.write("**Cost:**", round(cost, 2))

        fig = visualize_graph_with_path(G, path)
        st.pyplot(fig)

        # ====================== SAVE FOR REPORT PAGE ======================
        st.session_state['analysis_done'] = True
        st.session_state['last_path'] = path
        st.session_state['last_cost'] = round(cost, 2)
        st.session_state['last_algo'] = algo_key.replace("_", " ").title()
        st.session_state['last_source'] = source
        st.session_state['last_target'] = target

        st.success("✅ Data saved for Report page!")
    else:
        st.error("❌ No Path Found")
        st.session_state['analysis_done'] = False

# ====================== GRAPH METRICS ======================
st.divider()
st.markdown(
    '<h3 style="display:flex; align-items:center; gap:10px;"><span style="font-size:1.8rem;">📊</span> Graph Metrics</h3>',
    unsafe_allow_html=True
)

if st.button("Calculate Metrics", key="calc_metrics_btn"):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Avg Clustering", f"{nx.average_clustering(G):.4f}")
    with col2:
        max_deg = max(dict(G.degree()).values()) if G.number_of_nodes() > 0 else 0
        st.metric("Max Degree", max_deg)
    with col3:
        st.metric("Density", f"{nx.density(G):.4f}")

# ====================== FOOTER ======================
st.markdown("---")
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