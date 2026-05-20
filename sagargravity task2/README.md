# Face Authentication Web App

A simple face verification app built with FastAPI, DeepFace, and OpenCV. Upload or capture two face images in the browser and verify whether they belong to the same person.

## Features

- FastAPI backend serving a static frontend
- Face comparison using DeepFace with the `Facenet` model
- Image upload support
- Beautiful UI served from `static/index.html`

## Prerequisites

- Python 3.11 or later
- `pip` package manager
- Webcam access if you want to capture images using the browser

## Setup

1. Open a terminal in the project folder.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the app

Start the FastAPI server with:

```bash
python main.py
```

Once the server is running, open the app in your browser at:

```text
http://127.0.0.1:8000/
```

## How to use

1. Open `http://127.0.0.1:8000/` in your browser.
2. Allow camera access if you want to capture images directly.
3. Upload or capture two face images.
4. Click the verify button to check if the faces match.

## Notes

- If you use the webcam, grant permission when prompted by your browser.
- The verification result is based on the DeepFace similarity distance.
- The threshold is currently set to `0.4` in `main.py`.

## Project files

- `main.py` — FastAPI app and face verification logic
- `requirements.txt` — project dependencies
- `static/index.html` — frontend UI

---

Enjoy testing face authentication locally!