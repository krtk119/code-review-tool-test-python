def validate_payment(amount_cents, currency, card_last4):
    if amount_cents <= 0:
        return {"valid": False, "reason": "Amount must be positive"}
    if amount_cents > 5_000_000:
        return {"valid": False, "reason": "Amount exceeds maximum allowed"}
    if currency not in ("USD", "GBP", "EUR"):
        return {"valid": False, "reason": "Unsupported currency"}
    if not card_last4.isdigit() or len(card_last4) != 4:
        return {"valid": False, "reason": "Invalid card reference"}
    return {"valid": True}
