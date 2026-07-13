# 🚦 AI Traffic Signal System

An AI-powered Smart Traffic Signal System that uses **YOLOv8**, **OpenCV**, **Python**, **Flask**, and **SQLite** to detect vehicles, analyze traffic density, and dynamically control traffic signals.

---

## 📌 Project Overview

This project detects vehicles from multiple traffic cameras using the YOLOv8 object detection model. Based on the traffic density, it automatically selects the road that should receive the green signal and calculates an appropriate green signal duration.

The system also provides:
- Real-time vehicle detection
- Traffic analytics
- Dynamic signal timing
- Flask web dashboard
- SQLite database storage
- CSV report generation

---

## 🚀 Features

- 🚗 Real-time Vehicle Detection using YOLOv8
- 🚦 Dynamic Traffic Signal Control
- 📊 Traffic Density Analysis
- ⏱ Dynamic Green Signal Timer
- 🛣 Four-Road Traffic Management
- 📈 Traffic Analytics Graph
- 🌐 Flask Web Dashboard
- 💾 SQLite Database Integration
- 📄 CSV Report Generation
- 🤖 AI-based Decision Making

---

## 🛠 Technologies Used

- Python 3
- YOLOv8 (Ultralytics)
- OpenCV
- Flask
- SQLite3
- Matplotlib
- NumPy
- Jupyter Notebook

---

## 📁 Project Structure

```
AI-Traffic-Signal-System/
│
├── main.py
├── app.py
├── live_camera.py
├── detector.py
├── dashboard.py
├── traffic_logic.py
├── utils.py
│
├── models/
│   └── yolov8n.pt
│
├── videos/
│   ├── north.mp4
│   ├── south.mp4
│   ├── east.mp4
│   └── west.mp4
│
├── output/
│   ├── reports/
│   └── graphs/
│
├── traffic.db
├── traffic_report.csv
├── requirements.txt
└── README.md
```

---

## ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Traffic-Signal-System.git
```

### Move into Project Folder

```bash
cd AI-Traffic-Signal-System
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

---

## ▶ Run the Project

### Run Main AI Detection

```bash
python main.py
```

### Run Flask Dashboard

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📊 Sample
