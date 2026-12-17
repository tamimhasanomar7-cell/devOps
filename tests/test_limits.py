import pytest

from app.limits import check_transfer


@pytest.mark.parametrize(
    "amount, spent, allowed, reason",
    [
        (10_000, 0, True, "ok"),
        (500_000, 0, True, "ok"),                          # exactly on the limit
        (500_001, 0, False, "daily_limit_exceeded"),       # one cent over
        (1, 500_000, False, "daily_limit_exceeded"),
        (0, 0, False, "amount_must_be_positive"),
        (-5, 0, False, "amount_must_be_positive"),
    ],
)
def test_daily_limit(amount, spent, allowed, reason):
    assert check_transfer(amount, spent) == {"allowed": allowed, "reason": reason}
