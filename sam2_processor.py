# sam2_processor.py - REAL SAM 2 AI Detector
import cv2
import numpy as np
import os
import torch
from PIL import Image
import matplotlib.pyplot as plt

class RealSAM2Detector:
    """Real SAM 2 AI Detector"""
    def __init__(self):
        print("🚀 Loading SAM 2 AI Model...")
        try:
            # Import SAM 2
            from sam2.sam2_image_predictor import SAM2ImagePredictor
            from sam2.build_sam import build_sam2
            
            # Load model
            model_cfg = "sam2_hiera_small.yaml"
            model_checkpoint = "sam2_models/sam2_hiera_small.pt"
            
            # Build model
            self.sam = build_sam2(model_cfg, model_checkpoint, device="cpu")
            self.predictor = SAM2ImagePredictor(self.sam)
            print("✅ SAM 2 AI Model Loaded Successfully!")
            
        except Exception as e:
            print(f"⚠️ SAM 2 Loading Failed: {e}")
            print("Using OpenCV fallback...")
            self.predictor = None
    
    def detect_with_sam2(self, image_path):
        """Real SAM 2 detection"""
        if self.predictor is None:
            return self.detect_with_opencv(image_path)
        
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            return []
        
        # Convert to PIL
        pil_image = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        
        # Set image
        self.predictor.set_image(np.array(pil_image))
        
        # Auto-mask everything
        masks, scores, _ = self.predictor.predict()
        
        # Process masks to find nodes
        nodes = []
        for i, mask in enumerate(masks):
            if scores[i] > 0.5:  # Good confidence
                # Find contours in mask
                mask_np = mask.astype(np.uint8) * 255
                contours, _ = cv2.findContours(mask_np, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                
                for contour in contours:
                    area = cv2.contourArea(contour)
                    if 50 < area < 2000:  # Node size
                        (x, y), radius = cv2.minEnclosingCircle(contour)
                        nodes.append((int(x), int(y), int(radius)))
        
        return nodes[:50]  # Max 50 nodes
    
    def detect_with_opencv(self, image_path):
        """Fallback OpenCV detection"""
        img = cv2.imread(image_path)
        if img is None:
            return []
        
        # Simple circle detection
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        
        circles = cv2.HoughCircles(
            gray, cv2.HOUGH_GRADIENT, dp=1, minDist=20,
            param1=50, param2=30, minRadius=10, maxRadius=100
        )
        
        nodes = []
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for circle in circles[0, :]:
                x, y, r = circle
                nodes.append((x, y, r))
        
        return nodes
    
    def detect_edges(self, image_path):
        """Detect lines/edges in graph"""
        img = cv2.imread(image_path)
        if img is None:
            return []
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        
        # Detect lines
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, 50, minLineLength=50, maxLineGap=10)
        
        edge_list = []
        if lines is not None:
            for line in lines:
                x1, y1, x2, y2 = line[0]
                edge_list.append(((x1, y1), (x2, y2)))
        
        return edge_list
    
    def process_graph_image(self, image_path):
        """Full graph processing with AI"""
        print("🧠 AI is analyzing graph image...")
        
        # Detect nodes with SAM 2
        nodes = self.detect_with_sam2(image_path)
        
        # Detect edges
        edges = self.detect_edges(image_path)
        
        # Convert to graph data format
        graph_data = {
            "nodes": [],
            "edges": []
        }
        
        # Create nodes
        for i, (x, y, r) in enumerate(nodes):
            graph_data["nodes"].append({
                "id": f"N{i}",
                "label": f"Node {i}",
                "x": x,
                "y": y,
                "radius": r
            })
        
        # Create edges (simple nearest neighbor)
        for i, node1 in enumerate(nodes):
            for j, node2 in enumerate(nodes):
                if i < j:
                    x1, y1, _ = node1
                    x2, y2, _ = node2
                    distance = np.sqrt((x2-x1)**2 + (y2-y1)**2)
                    
                    # If nodes are close, add edge
                    if 50 < distance < 300:
                        graph_data["edges"].append({
                            "source": f"N{i}",
                            "target": f"N{j}",
                            "weight": int(distance / 10)
                        })
        
        print(f"✅ AI detected: {len(nodes)} nodes, {len(graph_data['edges'])} edges")
        return graph_data
    
    def visualize_results(self, image_path, output_path="ai_detection.png"):
        """Create visualization of detected graph"""
        nodes = self.detect_with_sam2(image_path)
        edges = self.detect_edges(image_path)
        
        img = cv2.imread(image_path)
        if img is None:
            return None
        
        output = img.copy()
        
        # Draw nodes
        for idx, (x, y, r) in enumerate(nodes):
            cv2.circle(output, (x, y), r, (0, 255, 0), 3)
            cv2.circle(output, (x, y), 2, (0, 0, 255), 3)
            cv2.putText(output, f"N{idx}", (x-10, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        # Draw edges
        for (x1, y1), (x2, y2) in edges:
            cv2.line(output, (x1, y1), (x2, y2), (255, 0, 0), 2)
        
        # Add info
        cv2.rectangle(output, (5, 5), (350, 100), (0, 0, 0), -1)
        cv2.putText(output, "SAM 2 AI Graph Detection", (10, 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(output, f"Nodes: {len(nodes)} | Edges: {len(edges)}", (10, 55),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(output, "Green: Nodes | Blue: Edges", (10, 85),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        cv2.imwrite(output_path, output)
        return output_path

# Global instance
REAL_SAM2_DETECTOR = None

def get_sam2_detector():
    """Get or create SAM 2 detector"""
    global REAL_SAM2_DETECTOR
    if REAL_SAM2_DETECTOR is None:
        REAL_SAM2_DETECTOR = RealSAM2Detector()
    return REAL_SAM2_DETECTOR

# Test
if __name__ == "__main__":
    detector = get_sam2_detector()
    print("🧪 Testing SAM 2 AI...")
    
    # Create test image
    test_img = np.ones((400, 600, 3), dtype=np.uint8) * 255
    cv2.circle(test_img, (100, 100), 20, (0, 0, 0), -1)
    cv2.circle(test_img, (200, 200), 15, (0, 0, 0), -1)
    cv2.circle(test_img, (300, 150), 25, (0, 0, 0), -1)
    cv2.line(test_img, (100, 100), (200, 200), (0, 0, 0), 2)
    cv2.line(test_img, (200, 200), (300, 150), (0, 0, 0), 2)
    
    cv2.imwrite("test_ai_graph.png", test_img)
    
    # Process
    result = detector.process_graph_image("test_ai_graph.png")
    print(f"✅ Test complete: {result}")