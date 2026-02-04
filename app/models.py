from enum import Enum
from uuid import uuid4
from datetime import datetime

class TokenSource(str, Enum):
    WALK_IN = "WALK_IN"
    ONLINE = "ONLINE"
    FOLLOW_UP = "FOLLOW_UP"
    PAID_PRIORITY = "PAID_PRIORITY"
    EMERGENCY = "EMERGENCY"

PRIORITY = {
    TokenSource.WALK_IN: 1,
    TokenSource.ONLINE: 2,
    TokenSource.FOLLOW_UP: 3,
    TokenSource.PAID_PRIORITY: 4,
    TokenSource.EMERGENCY: 5,
}

class TokenStatus(str, Enum):
    ACTIVE = "ACTIVE"
    WAITLIST = "WAITLIST"
    CANCELLED = "CANCELLED"
    NO_SHOW = "NO_SHOW"

class Token:
    def __init__(self, patient_name, source):
        self.id = str(uuid4())
        self.patient_name = patient_name
        self.source = source
        self.priority = PRIORITY[source]
        self.status = TokenStatus.ACTIVE
        self.created_at = datetime.now()

class Slot:
    def __init__(self, slot_id, capacity):
        self.slot_id = slot_id
        self.capacity = capacity
        self.tokens = []
        self.waitlist = []
        self.delay_minutes = 0
