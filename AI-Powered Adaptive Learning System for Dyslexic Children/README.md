🎯 Dyslexia Adaptive Learning System

A Full-Stack AI-Powered Adaptive Learning Platform designed to support children with dyslexia through intelligent, real-time personalized learning.

This system dynamically adjusts question difficulty using:

✅ Accuracy

❤️ Pulse Rate

👁 Camera Attention

🧠 Stress Level

🚀 Project Overview

This project contains:

🔹 React Frontend

🔹 Flask Backend

🔹 AI-based Adaptive Algorithm

🔹 Real-Time Camera Monitoring

🔹 Pulse Sensor Integration

🔹 Speech Recognition System

🔹 Performance & Progress Analytics

The system continuously analyzes user behavior and performance to provide personalized learning.

🧠 Core Features
🎯 Learning Modules

🧮 Math Module

🔤 Spelling Module

📖 Reading Module

Each module adapts difficulty dynamically after every question.

📊 Real-Time Adaptive System

Difficulty is adjusted using:

Accuracy + Stress Level + Attention Score + Pulse Rate

This ensures:

Lower stress → increase difficulty

High stress → decrease difficulty

Poor attention → reduce difficulty

High accuracy + calm state → challenge student

👁 Proctored Camera Monitoring

Face detection

Eye detection

Head pose tracking

Multiple face detection

Attention scoring

Looking away detection

❤️ Pulse Monitoring

Real-time pulse input via serial port

Stress inference using pulse variations

Pulse contributes to adaptive difficulty

🎤 Speech Recognition

Voice recording

Pronunciation evaluation

Speech-to-text for reading module

📈 Progress Tracking

Accuracy percentage

Streak tracking

Stress trend analysis

Attention history

Performance reports

Session analytics

🏗️ Technology Stack
🔹 Frontend

React 18

React Router DOM

Context API + Hooks

Axios

WebSocket API

Web Serial API (Pulse input)

Web Speech API

CSS3 (Responsive UI)

🔹 Backend

Python 3.11

Flask

SQLAlchemy

SQLite

OpenCV

MediaPipe

REST API Architecture

Real-Time Monitoring APIs

📂 Project Structure
Dyslexia-Adaptive-Learning-System/
│
├── dyslexia-frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── Dyslexia_Adaptive_backend/
│   ├── app/
│   │   ├── modules/
│   │   ├── routes/
│   │   ├── models/
│   │   └── utils/
│   ├── camera_integration.py
│   ├── run.py
│   └── config.py
│
└── README.md
⚙️ Installation Guide
1️⃣ Backend Setup
Prerequisites

Python 3.10+

pip

Steps
cd Dyslexia_Adaptive_backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python run.py

Backend runs at:

http://localhost:5001
2️⃣ Frontend Setup
Prerequisites

Node.js 16+

Steps
cd dyslexia-frontend
npm install
npm start

Frontend runs at:

http://localhost:3000
🔄 How Adaptive System Works (Theory)

For each question:

Student answers question

Accuracy calculated

Camera analyzes:

Face presence

Eye detection

Head pose

Pulse rate captured

Stress level estimated

Adaptive algorithm recalculates difficulty

Next question level adjusted instantly

This ensures true real-time personalization.

🧪 Testing

To test camera integration:

python camera_integration.py

To test backend API:

python run.py

To test full system:

Start backend

Start frontend

Open browser

Attempt questions

Observe difficulty adaptation

📦 Git Ignore

Only the following are ignored:

venv/

node_modules/

__pycache__/

build/

📌 Key Highlights

Real-time adaptation

Multi-parameter difficulty logic

Proctored camera monitoring

Hardware pulse integration

Child-friendly UI

Research-oriented architecture

Scalable modular design