# dataset_generator.py
import os
import numpy as np
import cv2
import random
import json

class DatasetGenerator:
    """Create 350+ graph dataset as mentioned in report"""
    
    def __init__(self):
        self.base_path = "dataset"
        self.images_path = os.path.join(self.base_path, "images")
        self.masks_path = os.path.join(self.base_path, "masks")
        
        # Create directories
        os.makedirs(self.images_path, exist_ok=True)
        os.makedirs(self.masks_path, exist_ok=True)
    
    def create_graph_image(self, graph_type="published"):
        """Create a single graph image"""
        # Image dimensions
        width, height = 600, 400
        
        # Create blank image
        if graph_type == "published":
            # Clean published graph
            img = np.ones((height, width, 3), dtype=np.uint8) * 255
            line_color = (0, 0, 0)  # Black
            node_color = (30, 144, 255)  # Blue
        else:
            # Hand-drawn style
            img = np.ones((height, width, 3), dtype=np.uint8) * 245
            line_color = (50, 50, 50)  # Dark gray
            node_color = (220, 20, 60)  # Red
        
        # Random number of nodes (3 to 12)
        num_nodes = random.randint(3, 12)
        nodes = []
        
        # Generate random node positions
        for i in range(num_nodes):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            radius = random.randint(15, 30)
            nodes.append({
                'id': i,
                'x': x,
                'y': y,
                'radius': radius
            })
        
        # Draw edges
        edges = []
        for i in range(num_nodes):
            # Each node connects to 1-3 other nodes
            num_connections = random.randint(1, min(3, num_nodes - 1))
            connections = random.sample(
                [j for j in range(num_nodes) if j != i], 
                num_connections
            )
            
            for j in connections:
                # Draw line
                x1, y1 = nodes[i]['x'], nodes[i]['y']
                x2, y2 = nodes[j]['x'], nodes[j]['y']
                
                # Add some randomness to lines for hand-drawn effect
                if graph_type == "handdrawn":
                    # Bezier curve for hand-drawn look
                    points = self.get_bezier_points(x1, y1, x2, y2)
                    for k in range(len(points)-1):
                        cv2.line(img, points[k], points[k+1], line_color, 2)
                else:
                    cv2.line(img, (x1, y1), (x2, y2), line_color, 2)
                
                edges.append((i, j))
        
        # Draw nodes
        for node in nodes:
            x, y, r = node['x'], node['y'], node['radius']
            
            if graph_type == "handdrawn":
                # Uneven circles for hand-drawn
                cv2.circle(img, (x, y), r, node_color, -1)
                cv2.circle(img, (x, y), r, (0, 0, 0), 2)
                
                # Add label
                label = f"N{node['id']}"
                cv2.putText(img, label, (x-10, y+5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
            else:
                # Perfect circles for published
                cv2.circle(img, (x, y), r, node_color, -1)
                cv2.circle(img, (x, y), r, (0, 0, 0), 2)
                
                # Add label
                label = f"Node {node['id']}"
                cv2.putText(img, label, (x-15, y+5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return img, nodes, edges
    
    def get_bezier_points(self, x1, y1, x2, y2):
        """Generate Bezier curve points for hand-drawn lines"""
        points = []
        t_values = np.linspace(0, 1, 10)
        
        # Control point with some randomness
        cx = (x1 + x2) // 2 + random.randint(-20, 20)
        cy = (y1 + y2) // 2 + random.randint(-20, 20)
        
        for t in t_values:
            # Quadratic Bezier curve
            x = int((1-t)**2 * x1 + 2*(1-t)*t * cx + t**2 * x2)
            y = int((1-t)**2 * y1 + 2*(1-t)*t * cy + t**2 * y2)
            points.append((x, y))
        
        return points
    
    def generate_dataset(self, num_images=350):
        """Generate complete dataset"""
        print(f"🚀 Generating {num_images} graph images...")
        
        dataset_info = {
            "total_images": num_images,
            "published_graphs": 0,
            "handdrawn_graphs": 0,
            "created_date": "2026-02-02"
        }
        
        for i in range(num_images):
            # Alternate between published and hand-drawn
            if i % 2 == 0:
                graph_type = "published"
                dataset_info["published_graphs"] += 1
            else:
                graph_type = "handdrawn"
                dataset_info["handdrawn_graphs"] += 1
            
            # Create image
            img, nodes, edges = self.create_graph_image(graph_type)
            
            # Save image
            img_filename = f"graph_{i+1:03d}_{graph_type}.png"
            img_path = os.path.join(self.images_path, img_filename)
            cv2.imwrite(img_path, img)
            
            # Create mask (simplified for demo)
            mask = self.create_mask(nodes, edges)
            mask_path = os.path.join(self.masks_path, f"mask_{i+1:03d}.png")
            cv2.imwrite(mask_path, mask)
            
            # Save metadata
            metadata = {
                "id": i+1,
                "filename": img_filename,
                "type": graph_type,
                "num_nodes": len(nodes),
                "num_edges": len(edges),
                "nodes": nodes,
                "edges": edges
            }
            
            metadata_path = os.path.join(self.images_path, f"meta_{i+1:03d}.json")
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            if (i + 1) % 50 == 0:
                print(f"✅ Generated {i+1}/{num_images} images...")
        
        # Save dataset info
        info_path = os.path.join(self.base_path, "dataset_info.json")
        with open(info_path, 'w') as f:
            json.dump(dataset_info, f, indent=2)
        
        print(f"\n🎉 Dataset generation complete!")
        print(f"📁 Images saved to: {self.images_path}")
        print(f"📊 Dataset info: {dataset_info}")
        
        return dataset_info
    
    def create_mask(self, nodes, edges):
        """Create segmentation mask for training"""
        mask = np.zeros((400, 600), dtype=np.uint8)
        
        # Mark nodes
        for node in nodes:
            cv2.circle(mask, (node['x'], node['y']), node['radius'], 255, -1)
        
        # Mark edges
        for edge in edges:
            # Find node positions
            node1 = nodes[edge[0]]
            node2 = nodes[edge[1]]
            
            # Draw line on mask
            cv2.line(mask, 
                    (node1['x'], node1['y']), 
                    (node2['x'], node2['y']), 
                    255, 5)
        
        return mask

# Run dataset generation
if __name__ == "__main__":
    generator = DatasetGenerator()
    dataset_info = generator.generate_dataset(350)
    
    # Also create a smaller version for quick testing
    test_generator = DatasetGenerator()
    test_generator.images_path = "dataset/test_images"
    test_generator.masks_path = "dataset/test_masks"
    os.makedirs(test_generator.images_path, exist_ok=True)
    os.makedirs(test_generator.masks_path, exist_ok=True)
    test_generator.generate_dataset(10)