"""Run-level monitoring metrics on a synthetic, independently labeled batch."""
from fractions import Fraction


def ratio(part, whole):
    return Fraction(len(part), len(whole)) if whole else None


def metrics(expected, complete, positives, alerts):
    alerts = set(alerts)
    if not (alerts <= complete <= expected and positives <= expected):
        raise ValueError("This example only scores complete runs in the scheduled batch")
    hits = alerts & positives
    return (
        ratio(complete, expected),
        ratio(hits, positives & complete),
        ratio(hits, positives),
        ratio(hits, alerts),
    )


if __name__ == "__main__":
    expected = set(range(1, 101))
    complete = set(range(1, 91))
    positives = set(range(1, 9)) | {91, 92}
    alerts = [1, 2, 3, 4, 5, 6, 9, 10]
    values = metrics(expected, complete, positives, alerts)
    assert values == (Fraction(9, 10), Fraction(3, 4), Fraction(3, 5), Fraction(3, 4))
    assert values == metrics(expected, complete, positives, alerts + [1, 9])
    assert metrics(expected, complete, positives, [])[-1] is None
    assert metrics(expected, complete, set(), alerts)[1:3] == (None, None)
    print("coverage, covered recall, end-to-end recall, precision")
    print(" ".join(f"{float(value):.0%}" for value in values))
