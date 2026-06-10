from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AccessRequest(BaseModel):
    card_id: str = None
    face_status: str = None

ALLOWED_CARDS = ["123456789", "987654321"]

@app.get("/")
def home():
    return {"message": "Server is running perfectly!"}

@app.get("/ping")
def ping():
    return {"status": "awake"}

@app.post("/check-access")
def check_access(data: AccessRequest):
    print(f"Request received: Card: {data.card_id}, Face: {data.face_status}")
    if data.card_id in ALLOWED_CARDS or data.face_status == "verified":
        return {
            "status": "approved",
            "message": "Access Granted! Welcome Ahmed Sabri",
            "open_gate": True
        }
    else:
        return {
            "status": "denied",
            "message": "Access Denied! Unauthorized",
            "open_gate": False
        }
