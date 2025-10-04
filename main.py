from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Reminder
from parser import parse_reminder
from storage import reminders

app = FastAPI()

# ✅ CORS setup (for Flutter web to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # sabhi origins allowed (for testing)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/reminders")
def get_reminders():
    return reminders

@app.post("/reminders")
def add_reminder(reminder: Reminder):
    if not reminder.datetime:
        reminder.datetime = parse_reminder(reminder.task)
    reminders.append(reminder.dict())
    return {"status": "success", "reminder": reminder.dict()}

@app.delete("/reminders/{index}")
def delete_reminder(index: int):
    if 0 <= index < len(reminders):
        reminders.pop(index)
        return {"status": "deleted"}
    return {"status": "invalid index"}
