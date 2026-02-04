from app.models import Slot, Token, TokenSource
from app.allocation import allocate_token

def test_priority_reallocation():
    slot = Slot("S1", 1)
    t1 = Token("Low", TokenSource.WALK_IN)
    t2 = Token("High", TokenSource.EMERGENCY)

    allocate_token(slot, t1)
    allocate_token(slot, t2)

    assert slot.tokens[0].patient_name == "High"
