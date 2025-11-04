# 🏀 Sports Events REST API — Internship Task 1 (SCRYMZ)

Developed by **Divyansh Kakkar**  
Built with **FastAPI + Python 3.14**

---

## 📌 Project Overview
This project implements a simple **RESTful API** for sports data management as required for **Task 1** of the SCRYMZ Python Developer Internship.  
The API supports CRUD operations for event records (create, read, update, delete) with JSON validation using **Pydantic**.

---

## ⚙️ Tech Stack
- **FastAPI** – backend framework  
- **Uvicorn** – ASGI server  
- **Pydantic** – data validation  
- **python-dotenv** – environment variable loading  

---

## 🚀 Setup & Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt


### ✅ API Testing Summary
All CRUD endpoints were tested successfully using FastAPI Swagger UI:

| Endpoint | Method | Status | Result |
|-----------|---------|--------|--------|
| /events | POST | 200 | Event created |
| /events/{id} | GET | 200 | Event retrieved |
| /events/{id} | PUT | 200 | Event updated |
| /events/{id} | DELETE | 204 | Event deleted successfully |


## 🎥 Demo Video
Watch the full working demo on Google Drive:
https://drive.google.com/file/d/1aAnNcecq4qCzaSlxfi14LDADijkPZhSL/view?usp=sharing