import os
import requests
from fastapi.testclient import TestClient
from main import app

# Download sample images
img1_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
img2_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"

img1_path = "img1.jpg"
img2_path = "img2.jpg"

headers = {'User-Agent': 'Mozilla/5.0'}

print("Downloading image 1...")
r1 = requests.get(img1_url, headers=headers)
with open(img1_path, 'wb') as f:
    f.write(r1.content)

print("Downloading image 2...")
r2 = requests.get(img2_url, headers=headers)
with open(img2_path, 'wb') as f:
    f.write(r2.content)

print("Starting test...")
client = TestClient(app)

with open(img1_path, "rb") as f1, open(img2_path, "rb") as f2:
    files = {
        "image1": ("img1.jpg", f1, "image/jpeg"),
        "image2": ("img2.jpg", f2, "image/jpeg")
    }
    print("Sending request to /verify...")
    response = client.post("/verify", files=files)
    print("Response status:", response.status_code)
    print("Response json:", response.json())
