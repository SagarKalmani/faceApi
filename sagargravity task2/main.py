import os
import cv2
import numpy as np
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from deepface import DeepFace

app = FastAPI(title="Face Authentication Service")

# Mount the static directory to serve the frontend UI
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

def load_image_into_numpy_array(data: bytes) -> np.ndarray:
    npimg = np.frombuffer(data, np.uint8)
    frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    return frame

@app.post("/verify")
async def verify_faces(image1: UploadFile = File(...), image2: UploadFile = File(...)):
    try:
        contents1 = await image1.read()
        contents2 = await image2.read()

        img1_np = load_image_into_numpy_array(contents1)
        img2_np = load_image_into_numpy_array(contents2)

        if img1_np is None or img2_np is None:
            raise HTTPException(status_code=400, detail="Invalid image file(s).")

        
        result = DeepFace.verify(
            img1_path=img1_np,
            img2_path=img2_np,
            model_name="Facenet",
            detector_backend="opencv",
            enforce_detection=True
        )

        # Use distance threshold to determine if faces match
        distance = result.get("distance", 1.0)
        threshold = 0.4  # Adjust based on model sensitivity; lower values are stricter
        verification_result = "same person" if distance < threshold else "different person"
        
        
        similarity_score = max(0.0, 1.0 - distance) # Basic transformation, varies by metric

        # DeepFace returns facial_areas in format: {'x': int, 'y': int, 'w': int, 'h': int}
        facial_areas = result.get("facial_areas", {})

        return JSONResponse({
            "verification_result": verification_result,
            "similarity_score": similarity_score,
            "distance": distance,
            "bounding_boxes": {
                "image1": facial_areas.get("img1", {}),
                "image2": facial_areas.get("img2", {})
            }
        })

    except ValueError as e:
        
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
