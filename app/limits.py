"""Daily transfer limit rule. Amounts are whole cents to avoid rounding errors."""

DAILY_LIMIT_CENTS = 500_000  # EUR 5,000


def check_transfer(amount_cents, spent_today_cents, limit_cents=DAILY_LIMIT_CENTS):
    if amount_cents <= 0:
        return {"allowed": False, "reason": "amount_must_be_positive"}
    if spent_today_cents + amount_cents > limit_cents:
        return {"allowed": False, "reason": "daily_limit_exceeded"}
    return {"allowed": True, "reason": "ok"}
