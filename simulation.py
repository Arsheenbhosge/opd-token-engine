from app.models import Slot, Token, TokenSource
from app.allocation import allocate_token
from time import sleep

slot = Slot("Dr_A_9_10", 2)

patients = [
    ("Amit", TokenSource.WALK_IN),
    ("Riya", TokenSource.ONLINE),
    ("Suresh", TokenSource.PAID_PRIORITY),
    ("Emergency", TokenSource.EMERGENCY),
]

for name, source in patients:
    token = Token(name, source)
    print(name, "->", allocate_token(slot, token))

print("\nActive Tokens:")
for t in slot.tokens:
    print(t.patient_name)

print("\nWaitlist:")
for t in slot.waitlist:
    print(t.patient_name)
