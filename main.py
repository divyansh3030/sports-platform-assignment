from fastapi import FastAPI
from dotenv import load_dotenv
import os

load_dotenv()  # loads environment variables from .env file

app = FastAPI(title="Sports Events API")  # <-- this is the key part!

events_db = []  # temporary in-memory storage


# ---------- POST ----------
@app.post("/events")
def create_event(event: dict):
    event_id = len(events_db) + 1
    new_event = {"id": event_id, **event}
    events_db.append(new_event)
    return {"message": "Event created", "event_id": event_id}


# ---------- GET (Single) ----------
@app.get("/events/{event_id}")
def get_event(event_id: int):
    for event in events_db:
        if event["id"] == event_id:
            return event
    return {"error": "Event not found"}


# ---------- GET (All) ----------
@app.get("/events")
def get_all_events():
    return events_db


# ---------- PUT ----------
@app.put("/events/{event_id}")
def update_event(event_id: int, new_score: int):
    for event in events_db:
        if event["id"] == event_id:
            event["score"] = new_score
            return {"message": "Score updated", "event": event}
    return {"error": "Event not found"}


# ---------- DELETE ----------
@app.delete("/events/{event_id}", status_code=204)
def delete_event(event_id: int):
    for event in events_db:
        if event["id"] == event_id:
            events_db.remove(event)
            return
    return {"error": "Event not found"}
