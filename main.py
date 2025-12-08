import cv2
import numpy as np
import json  
import torch
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from ultralytics import YOLO

app = FastAPI()

templates = Jinja2Templates(directory="templates")


if torch.cuda.is_available():
    DEVICE = "cuda"
    USE_HALF = True
else:
    DEVICE = "cpu"
    USE_HALF = False

# Load Model
try:
    model = YOLO("best.pt").to(DEVICE) 
    print(f"Model successfully loaded onto {DEVICE}!")
except Exception as e:
    print(f"CRITICAL ERROR loading model: {e}")

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    # PERBAIKAN 2: Bungkus loop dalam blok try
    try:
        while True:
            data = await websocket.receive_bytes()
            nparr = np.frombuffer(data, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            # Deteksi
            results = model.predict(frame, conf=0.5, imgsz=480, verbose=False, half=USE_HALF, device=DEVICE)
            
            # Ambil data deteksi saja (Tanpa gambar)
            detections = []
            for result in results:
                for box in result.boxes:
                    # Ambil koordinat x1, y1, x2, y2 dan labelnya
                    coords = box.xyxy[0].tolist() 
                    conf = float(box.conf[0])
                    cls_id = int(box.cls[0])
                    label = result.names[cls_id]
                    
                    detections.append({
                        "box": coords,
                        "label": label,
                        "conf": conf
                    })

            # Kirim JSON
            await websocket.send_text(json.dumps(detections))
            
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"Error: {e}")