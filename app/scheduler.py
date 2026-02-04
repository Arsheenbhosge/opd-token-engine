from datetime import datetime, timedelta
from app.config import NO_SHOW_GRACE_MINUTES
from app.models import TokenStatus

def handle_no_shows(slot):
    now = datetime.now()
    for token in list(slot.tokens):
        if now - token.created_at > timedelta(minutes=NO_SHOW_GRACE_MINUTES):
            token.status = TokenStatus.NO_SHOW
            slot.tokens.remove(token)
            if slot.waitlist:
                promoted = slot.waitlist.pop(0)
                promoted.status = TokenStatus.ACTIVE
                slot.tokens.append(promoted)

def apply_doctor_delay(slot, delay_minutes):
    slot.delay_minutes += delay_minutes
