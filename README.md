🎭 Real-Time Emotion Detection (YOLOv11 + FastAPI)
A high-performance, real-time facial emotion detection web application. This project leverages the power of YOLOv11 for object detection and FastAPI with WebSockets for low-latency video streaming.

## 📂 Dataset
This project was trained using the **Human Face Emotions** dataset from Roboflow. Due to repository size limitations, the raw data is not included here.
* **Source:** [Human Face Emotions on Roboflow Universe](https://universe.roboflow.com/emotions-dectection/human-face-emotions)
* **Format:** YOLOv11
* **Classes:** `anger`, `contempt`, `disgust`, `fear`, `happy`, `neutral`, `sad`, `surprise`

🚀 Key Features
Real-Time Detection: Detects facial emotions instantly via webcam.
High Performance: Uses WebSockets for full-duplex communication, eliminating HTTP overhead.
Optimized Rendering: Server sends lightweight JSON coordinates instead of images; bounding boxes are rendered on the Client-side (HTML5 Canvas).
GPU Acceleration: Fully supports NVIDIA CUDA for high FPS inference.
Smart Flow Control: Implements synchronous frame handling to prevent server overload and lag.

🛠️ Tech Stack
Model: YOLOv11 (Custom trained on Human Face Emotions dataset).
Backend: Python, FastAPI, Uvicorn.
Frontend: HTML5, CSS3, JavaScript (Native Canvas API).
Computer Vision: OpenCV, NumPy.
Protocol: WebSockets.


📂 Project Structure

├── best.pt                # Trained YOLOv11 Model weights (Output)
├── main.py                # FastAPI Backend Application
├── training.ipynb         # Model Training file
├── requirements.txt       # Python Dependencies
├── .gitignore             # Git ignore rules
└── templates/
    └── index.html         # Frontend Interface (Webcam & Rendering)


How to Run
1. Start the FastAPI server: "python -m uvicorn main:app --reload"
2. Open your browser (Chrome/Edge recommended) and navigate to http://127.0.0.1:8000
3. Allow camera permissions.
