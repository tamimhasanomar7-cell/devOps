from scripts.canary_gate import decide


def test_healthy_canary_is_promoted():
    assert decide(19, 19000, 1, 1000, 210)[0] == 0


def test_high_error_rate_rolls_back():
    assert decide(19, 19000, 12, 1000, 210)[0] == 1


def test_slow_canary_rolls_back():
    assert decide(19, 19000, 1, 1000, 650)[0] == 1


def test_low_traffic_waits():
    assert decide(19, 19000, 0, 40, 210)[0] == 2
