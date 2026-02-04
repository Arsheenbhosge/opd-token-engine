from fastapi import FastAPI
from app.models import Slot, Token, TokenSource
from app.allocation import allocate_token
from app.scheduler import handle_no_shows, apply_doctor_delay
from fastapi import HTTPException
from typing import Dict, List
from app.models import Token

TOKENS: Dict[str, List[Token]] = {}
SLOTS: Dict[str, Slot] = {}

app = FastAPI(title="OPD Token Allocation Engine")


SLOTS = {
    "D1_9_10": Slot("D1_9_10", 3),
    "D2_9_10": Slot("D2_9_10", 3),
    "D3_9_10": Slot("D3_9_10", 3),
}

@app.post("/tokens")
def create_token(patient_name: str, slot_id: str, source: str):
    
    if slot_id not in SLOTS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid slot_id {slot_id}. Available slots: {list(SLOTS.keys())}"
        )

    token = {
        "patient_name": patient_name,
        "source": source
    }

    result = allocate_token(SLOTS[slot_id], token)
    return result

@app.post("/slots/{slot_id}/delay")
def doctor_delay(slot_id: str, minutes: int):
    apply_doctor_delay(SLOTS[slot_id], minutes)
    return {"message": f"Doctor delayed by {minutes} minutes"}

@app.post("/slots/{slot_id}/check-no-shows")
def check_no_shows(slot_id: str):
    handle_no_shows(SLOTS[slot_id])
    return {"message": "No-show check completed"}

@app.get("/slots/{slot_id}")
def slot_status(slot_id: str):
    slot_id = str(slot_id)

    if slot_id not in SLOTS:
        raise HTTPException(status_code=400, detail="Invalid slot_id")

    tokens = TOKENS.get(slot_id, [])

    return {
        "slot_id": slot_id,
        "total_tokens": len(tokens),
        "active": [t.patient_name for t in tokens],
        "tokens": tokens
    }


@app.get("/")
def health_check():
    return {"status": "OPD Token Engine running"}
