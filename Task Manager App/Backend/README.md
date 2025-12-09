# ✅ Task Manager App (Python + React)

A clean and simple **full-stack Task Manager** where users can add tasks, delete them, and mark them as complete.  
The backend is built with **Python Flask**, and the frontend is created using **React (Vite)**.  
Data is stored in a lightweight **JSON file**, making the project perfect for beginners learning full-stack development.

---

## 📦 Features

- Add new tasks  
- Mark tasks as completed  
- Delete tasks  
- Auto-refresh after operations  
- Full REST API  
- React frontend + Flask backend  

---

## 📁 Folder Structure

task-manager/
│
├── backend/
│ ├── app.py
│ ├── db.json
│ ├── requirements.txt
│ └── README.md
│
└── frontend/
├── src/
│ ├── App.jsx
│ ├── api.js
│ └── components/
└── package.json

yaml
Copy code

---

## 🚀 How to Run

### 1️⃣ Backend (Python Flask)
cd backend
pip install -r requirements.txt
python app.py

yaml
Copy code
Backend running at: **http://127.0.0.1:5000**

---

### 2️⃣ Frontend (React Vite)
cd frontend
npm install
npm run dev

yaml
Copy code
Frontend running at: **http://localhost:5173**

---

## 🧪 API Endpoints

| Method | Endpoint       | Description        |
|--------|----------------|--------------------|
| GET    | /tasks         | Get all tasks      |
| POST   | /tasks         | Add a new task     |
| PATCH  | /tasks/<id>    | Toggle completed   |
| DELETE | /tasks/<id>    | Delete a task      |

---

## 📜 License

This project is open-source under the **MIT License**.

---

## 💡 Tech Stack

**Tech:** Python, Flask, Flask-CORS, React, JavaScript, Vite, HTML, CSS, JSON Storage