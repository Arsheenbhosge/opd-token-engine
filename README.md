# OPD Token Allocation Engine

## Problem
Hospitals allocate OPD tokens across fixed doctor time slots. Real-world scenarios like
emergencies, cancellations, and priority patients require dynamic reallocation.

## Solution
A FastAPI-based backend service that:
- Enforces hard slot limits
- Prioritizes tokens based on source
- Dynamically reallocates tokens
- Handles cancellations and waitlists

## Token Priority
1. Emergency
2. Paid Priority
3. Follow-up
4. Online
5. Walk-in

## Allocation Logic
- If slot has capacity → allocate
- If full → replace lowest priority if possible
- Otherwise → waitlist

## APIs
- POST /tokens
- POST /tokens/{token_id}/cancel
- GET /slots/{slot_id}

## Edge Cases
- Emergency override
- No-show treated as cancellation
- Waitlisted token auto-promoted

## Assumptions
- Single-day simulation
- In-memory storage
- Sequential processing

## How to Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
open - open - http://127.0.0.1:8000/docs
