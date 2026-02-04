from app.models import TokenStatus

def allocate_token(slot, token):
    if len(slot.tokens) < slot.capacity:
        slot.tokens.append(token)
        return "ALLOCATED"

    lowest = min(slot.tokens, key=lambda t: t.priority)

    if token.priority > lowest.priority:
        slot.tokens.remove(lowest)
        lowest.status = TokenStatus.WAITLIST
        slot.waitlist.append(lowest)
        slot.tokens.append(token)
        return "REALLOCATED"

    token.status = TokenStatus.WAITLIST
    slot.waitlist.append(token)
    return "WAITLISTED"
