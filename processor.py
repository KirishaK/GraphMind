import networkx as nx
import numpy as np
import cv2
import matplotlib.pyplot as plt

# ---------------- NODE VALIDATION ----------------
def is_valid_node(gray, cx, cy, r):
    h, w = gray.shape
    if cx - r < 0 or cx + r >= w or cy - r < 0 or cy + r >= h:
        return False

    mask = np.zeros((h, w), dtype=np.uint8)
    cv2.circle(mask, (cx, cy), int(r * 0.7), 255, -1)
    mean_val = cv2.mean(gray, mask=mask)[0]

    return mean_val <= 250


# ---------------- IMAGE GRAPH DETECTION ----------------
def detect_graph_from_image(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return [], []

    h, w = img.shape[:2]
    scale = 1000 / w
    img = cv2.resize(img, None, fx=scale, fy=scale)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (9, 9), 2)

    circles = cv2.HoughCircles(
        blurred, cv2.HOUGH_GRADIENT,
        dp=1.2, minDist=50,
        param1=100, param2=30,
        minRadius=20, maxRadius=80
    )

    nodes = []
    node_centers = []

    if circles is not None:
        circles = np.uint16(np.around(circles))
        for circle in circles[0, :]:
            cx, cy, r = circle
            if is_valid_node(gray, cx, cy, r):
                node_id = str(len(nodes) + 1)
                nodes.append({"id": node_id, "label": node_id})
                node_centers.append((int(cx), int(cy), node_id, int(r)))

    edges = []
    thresh = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        11, 2
    )

    for i in range(len(node_centers)):
        for j in range(i + 1, len(node_centers)):
            x1, y1, id1, r1 = node_centers[i]
            x2, y2, id2, r2 = node_centers[j]

            # Distance (safe)
            dist = np.hypot(float(x2) - float(x1), float(y2) - float(y1))

            line_mask = np.zeros_like(gray)
            cv2.line(line_mask, (x1, y1), (x2, y2), 255, 3)

            # Remove node circles area
            cv2.circle(line_mask, (x1, y1), r1 + 10, 0, -1)
            cv2.circle(line_mask, (x2, y2), r2 + 10, 0, -1)

            intersection = cv2.bitwise_and(thresh, line_mask)
            pixel_count = cv2.countNonZero(intersection)

            # 🔥 IMPORTANT: stricter condition → avoids false direct edges
            if pixel_count > (dist * 0.5):
                edges.append({
                    "source": id1,
                    "target": id2,
                    "weight": float(round(dist, 2))   # 🔥 use distance as weight
                })

    return nodes, edges


# ---------------- GRAPH CREATION ----------------
def create_graph_from_data(nodes, edges, directed=False):
    G = nx.DiGraph() if directed else nx.Graph()

    for node in nodes:
        G.add_node(str(node['id']))

    for edge in edges:
        G.add_edge(
            str(edge['source']),
            str(edge['target']),
            weight=float(edge.get('weight', 1))
        )

    return G


# ---------------- GRAPH METRICS ----------------
def calculate_graph_metrics(G):
    if G is None:
        return {}

    return {
        "num_nodes": G.number_of_nodes(),
        "num_edges": G.number_of_edges(),
        "density": nx.density(G) if G.number_of_nodes() > 1 else 0,
        "type": "Directed" if G.is_directed() else "Undirected"
    }


# ---------------- SHORTEST PATH ----------------
def shortest_path(G, source, target, algorithm="dijkstra"):
    try:
        source = str(source)
        target = str(target)

        if source not in G.nodes() or target not in G.nodes():
            return None

        if algorithm == "bellman_ford":
            path = nx.bellman_ford_path(G, source, target, weight='weight')
        else:
            path = nx.dijkstra_path(G, source, target, weight='weight')

        # 🔥 ensures full path like ['1','5','6','4']
        return path

    except nx.NetworkXNoPath:
        return None
    except Exception as e:
        print("Error:", e)
        return None


# ---------------- AUTO SELECT ----------------
def auto_select_algorithm(G):
    if G.number_of_nodes() == 0:
        return "dijkstra", "No graph loaded"

    has_negative = any(data.get('weight', 1) < 0 for _, _, data in G.edges(data=True))

    if has_negative:
        return "bellman_ford", "Negative weights detected"

    return "dijkstra", "Optimal for non-negative weights"


# ---------------- VISUALIZATION ----------------
def visualize_graph_with_path(G, path=None):
    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(8, 6))

    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=800)
    nx.draw_networkx_edges(G, pos, edge_color='gray')

    if path and len(path) > 1:
        path_edges = list(zip(path, path[1:]))

        nx.draw_networkx_edges(
            G, pos,
            edgelist=path_edges,
            edge_color='red',
            width=3
        )

        nx.draw_networkx_nodes(
            G, pos,
            nodelist=path,
            node_color='orange',
            node_size=900
        )

    nx.draw_networkx_labels(G, pos)

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.axis("off")
    return plt


# ================= CSV GRAPH LOADER =================
def load_graph_from_csv(uploaded_file):
    import pandas as pd

    try:
        df = pd.read_csv(uploaded_file)
    except:
        return nx.Graph()

    G = nx.Graph()

    for _, row in df.iterrows():
        try:
            G.add_edge(
                str(row["source"]),
                str(row["target"]),
                weight=float(row["weight"])
            )
        except:
            continue

    return G