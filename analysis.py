"""Compare two reporting rules using synthetic support requests."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from random import Random


@dataclass(frozen=True)
class Request:
    number: int
    opened: datetime
    resolved: datetime
    department: str


def sample():
    """Build a reproducible example with no real tickets or personal data."""
    rng = Random(42)
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    rows = []
    # Each group specifies department, hours to resolution and ticket count.
    for label, hours, count in [
        ("IT", 12, 35), ("IT", 32, 5),
        ("Facilities", 18, 33), ("Facilities", 48, 7),
        ("", 24, 12), ("", 36, 8),
    ]:
        for _ in range(count):
            opened = start + timedelta(minutes=rng.randrange(28 * 24 * 60))
            rows.append(Request(len(rows) + 1, opened, opened + timedelta(hours=hours), label))
    rng.shuffle(rows)
    return rows


@dataclass(frozen=True)
class Result:
    on_time: int
    total: int

    @property
    def rate(self):
        return self.on_time / self.total if self.total else None

    def __str__(self):
        rate = "N/A" if self.rate is None else f"{self.rate:.1%}"
        return f"{self.on_time}/{self.total} ({rate})"


def summarize(rows):
    """Count resolved requests taking at most 24 elapsed hours, inclusive."""
    timely = sum(row.resolved - row.opened <= timedelta(days=1) for row in rows)
    return Result(timely, len(rows))


def compare(rows):
    rows = list(rows)
    seen = set()
    labeled, unlabeled = [], []
    for row in rows:
        if row.number in seen:
            raise ValueError(f"Duplicate request ID {row.number}")
        seen.add(row.number)
        if row.resolved < row.opened:
            raise ValueError(f"Negative duration for request {row.number}")
        group = labeled if row.department.strip() else unlabeled
        group.append(row)

    overall = summarize(rows)
    known = summarize(labeled)
    missing = summarize(unlabeled)
    if (known.total + missing.total != overall.total or
            known.on_time + missing.on_time != overall.on_time):
        raise ValueError("Group counts do not reconcile with the full sample")
    return overall, known, missing


def main():
    overall, known, missing = compare(sample())
    print("Synthetic requests resolved within 24 hours")
    print(f"All requests         {overall}")
    print(f"Department present   {known}")
    print(f"Department missing   {missing}")
    if known.rate is not None and overall.rate is not None:
        change = 100 * (known.rate - overall.rate)
        print(f"Effect of excluding unlabeled requests: {change:+.1f} percentage points")
    print("Review: Does the metric require a department label?")


if __name__ == "__main__":
    main()
