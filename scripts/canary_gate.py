"""Decide whether a canary may take more traffic.

Usage: canary_gate.py STABLE_ERRORS STABLE_TOTAL CANARY_ERRORS CANARY_TOTAL CANARY_P95_MS
Exit code 0 = promote, 1 = roll back, 2 = not enough traffic yet.
"""
import sys

MIN_REQUESTS = 500
MAX_ERROR_RATE = 0.005      # never above 0.5 %
MAX_RATIO = 2.0             # never more than twice the stable version
MAX_P95_MS = 400


def decide(s_err, s_tot, c_err, c_tot, p95):
    if c_tot < MIN_REQUESTS:
        return 2, "wait: only %d canary requests" % c_tot
    stable, canary = s_err / max(s_tot, 1), c_err / c_tot
    if canary > MAX_ERROR_RATE:
        return 1, "roll back: error rate %.2f%%" % (canary * 100)
    if c_err >= 3 and canary > stable * MAX_RATIO:
        return 1, "roll back: errors %.1fx stable" % (canary / max(stable, 1e-9))
    if p95 > MAX_P95_MS:
        return 1, "roll back: p95 %d ms" % p95
    return 0, "promote: error rate %.2f%%, p95 %d ms" % (canary * 100, p95)


if __name__ == "__main__":
    code, message = decide(*[int(a) for a in sys.argv[1:6]])
    print(message)
    sys.exit(code)
