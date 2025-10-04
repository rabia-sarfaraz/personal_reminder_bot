from pydantic import BaseModel

class Reminder(BaseModel):
    task: str
    datetime: str = None  # Optional, AI will suggest
    category: str = "General"
