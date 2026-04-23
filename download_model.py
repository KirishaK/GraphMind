import urllib.request
import os

print("📥 Downloading SAM 2 model...")
url = "https://dl.fbaipublicfiles.com/segment_anything_2/072824/sam2_hiera_small.pt"
os.makedirs("sam2_models", exist_ok=True)
filepath = "sam2_models/sam2_hiera_small.pt"

urllib.request.urlretrieve(url, filepath)
print(f"✅ Downloaded: {os.path.getsize(filepath)/(1024*1024):.1f} MB")