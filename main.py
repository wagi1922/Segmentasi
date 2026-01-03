from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import cv2
import numpy as np
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def apply_segmentation(img, technique):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    if technique == "otsu":
        # Algoritma Otsu [cite: 107, 108]
        _, result = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    elif technique == "iterative":
        # Algoritma Iterative
        T = np.mean(gray)
        while True:
            prev_T = T
            g1 = gray[gray > T]
            g2 = gray[gray <= T]
            mu1 = np.mean(g1) if len(g1) > 0 else 0
            mu2 = np.mean(g2) if len(g2) > 0 else 0
            T = (mu1 + mu2) / 2
            if abs(T - prev_T) < 0.5:
                break
        _, result = cv2.threshold(gray, T, 255, cv2.THRESH_BINARY)
        
    elif technique == "multilevel":
        # Algoritma Multilevel Range 150-200 [cite: 142, 159]
        result = cv2.inRange(gray, 150, 200)

    elif technique == "canny":
        # Algoritma Canny [cite: 177]
        result = cv2.Canny(gray, 100, 200)

    elif technique == "binary":
        # Algoritma Binary
        _, result = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)
    else:
        result = gray
        
    return result

@app.post("/segmentasi")
async def segment_image(file: UploadFile = File(...), technique: str = Form(...)):
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    processed_img = apply_segmentation(img, technique)
    _, buffer = cv2.imencode('.jpg', processed_img)
    return StreamingResponse(io.BytesIO(buffer), media_type="image/jpeg")