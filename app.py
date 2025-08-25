from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, FileResponse
from ultralytics import YOLO
import cv2
import numpy as np
import shutil
import uuid
import os

app = FastAPI()

# Load YOLO model once (not every request!)
model_path = "runs/detect/train/weights/best.pt"
model = YOLO(model_path)

UPLOAD_DIR = "uploads"
RESULTS_DIR = "results"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    # Save uploaded file
    file_id = str(uuid.uuid4())
    input_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"
    output_path = f"{RESULTS_DIR}/{file_id}.jpg"

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run detection
    results = model(input_path, conf=0.4)

    accident_detected = False
    image = cv2.imread(input_path)

    for r in results:
        for box in r.boxes:
            accident_detected = True
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f"Class {cls} ({conf:.2f})"
            cv2.putText(image, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Save annotated image
    cv2.imwrite(output_path, image)

    return JSONResponse({
        "accident_detected": accident_detected,
        "image_url": f"/results/{file_id}.jpg"
    })


@app.get("/results/{filename}")
async def get_result(filename: str):
    return FileResponse(f"{RESULTS_DIR}/{filename}")
