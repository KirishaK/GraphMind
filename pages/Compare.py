import streamlit as st
import pandas as pd
import time
import networkx as nx

from processor import (
    shortest_path,
    visualize_graph_with_path,
    calculate_graph_metrics,
    auto_select_algorithm
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Algorithm Comparison - GraphMind",
    page_icon="⚖️",
    layout="wide"
)

# ---------------- LOGIN CHECK ----------------
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.switch_page("pages/Login.py")
    st.stop()

# ================= CSS =================
st.markdown("""
<style>

.stApp {
    background-color: #f8faff;
}

/* NAVBAR */
.nav-container {
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    border-radius: 16px;
    padding: 10px 30px;
    margin: 10px auto 40px auto;
}

/* LOGO */
.logo-container {
    font-size: 2.3rem;
    font-weight: 900;
    background: linear-gradient(90deg,#6b21a8,#a855f7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Recommendation Box */
.recommendation-box {
    padding: 15px;
    border-radius: 8px;
    border-left: 5px solid #10b981;
    background-color: #ecfdf5;
}

/* FOOTER */
.footer-container {
    background-color: #064e3b !important;
    color: #ecfdf5 !important;
    padding: 50px 10% !important;
    margin-top: 80px;
    width: 100vw;

    position: relative;
    left: 50%;
    right: 50%;
    margin-left: -50vw;
    margin-right: -50vw;
}

.footer-link {
    color: #ecfdf5 !important;
    text-decoration: none;
    display: block;
    margin-bottom: 8px;
    font-size: 0.9rem;
    opacity: 0.8;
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

# ---------------- PAGE TITLE ----------------
st.markdown(
    '<h2 style="margin-bottom:25px;">⚖️ Algorithm Comparison</h2>',
    unsafe_allow_html=True
)

# ---------------- GRAPH SESSION DATA ----------------
if 'G' in st.session_state and st.session_state.G is not None:

    G = st.session_state.G
    nodes = sorted(list(G.nodes()))

    if len(nodes) < 2:
        st.warning("Minimum 2 nodes required.")

    else:
        st.success(f"Graph loaded with {len(nodes)} nodes")

        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox("Source Node", nodes, index=0)

        with col2:
            target = st.selectbox("Destination Node", nodes, index=len(nodes)-1)

        # ---------------- RUN COMPARISON ----------------
        if st.button("Run Comparison", type="primary", use_container_width=True):

            algorithms = ["dijkstra", "bellman_ford"]

            results = []
            paths = {}

            for algo in algorithms:

                start_time = time.perf_counter()
                path = shortest_path(G, source, target, algorithm=algo)
                exec_time = (time.perf_counter() - start_time) * 1000

                paths[algo] = path

                cost = 0
                if path:
                    for i in range(len(path)-1):
                        cost += G[path[i]][path[i+1]].get('weight',1)
                else:
                    cost = "Infinity"

                results.append({
                    "Algorithm": algo.replace("_"," ").title(),
                    "Path Found": "Yes" if path else "No",
                    "Total Cost": cost,
                    "Execution Time (ms)": f"{exec_time:.4f}"
                })

            st.subheader("📊 Comparison Results")
            st.table(pd.DataFrame(results))

            st.divider()

            # Visualization
            st.subheader("🗺️ Visualization")

            v1, v2 = st.columns(2)

            with v1:
                st.info("Dijkstra Path")
                if paths["dijkstra"]:
                    fig1 = visualize_graph_with_path(G, paths["dijkstra"])
                    st.pyplot(fig1)
                else:
                    st.warning("No path found")

            with v2:
                st.info("Bellman-Ford Path")
                if paths["bellman_ford"]:
                    fig2 = visualize_graph_with_path(G, paths["bellman_ford"])
                    st.pyplot(fig2)
                else:
                    st.warning("No path found")

            # Recommendation Section
            st.divider()
            st.subheader("🧠 Which Algorithm to Use?")

            col1, col2 = st.columns(2)

            with col1:
                st.write("Graph Analysis")

                has_negative = any(
                    d.get('weight',1) < 0
                    for u,v,d in G.edges(data=True)
                )

                is_sparse = nx.density(G) < 0.2

                if not has_negative:
                    st.write("✅ No negative weights → Dijkstra optimal")
                else:
                    st.write("⚠ Negative weights → Use Bellman-Ford")

                if is_sparse:
                    st.write("📂 Sparse graph → Both algorithms OK")
                else:
                    st.write("📊 Dense graph → Dijkstra faster")

            with col2:
                best_algo, reason = auto_select_algorithm(G)

                st.markdown(f"""
                <div class="recommendation-box">
                <b>Use {best_algo.title()} Algorithm</b><br>
                {reason}. {best_algo.title()} is faster for your graph.
                </div>
                """, unsafe_allow_html=True)

else:
    st.warning("Graph data not found!")
    if st.button("Go to Upload Page"):
        st.switch_page("pages/Upload.py")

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