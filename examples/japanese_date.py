"""Convert an old Japanese date to a Western date with eras.csv and calendar.csv.

    python3 examples/japanese_date.py 天保 3 閏11 10     ->  1832-12-31

No dependency. Dates before 15 October 1582 come out in the Julian calendar, later ones in the Gregorian.
"""
import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


ERAS = {row["era"]: row for row in read("eras.csv")}
YEARS = {int(row["year"]): row for row in read("calendar.csv")}


def to_day_number(year, month, day, julian):
    a = (14 - month) // 12
    y, m = year + 4800 - a, month + 12 * a - 3
    n = day + (153 * m + 2) // 5 + 365 * y + y // 4
    return n - 32083 if julian else n - y // 100 + y // 400 - 32045


def from_day_number(n):
    if n < 2299161:  # 15 October 1582
        b, c = 0, n + 32082
    else:
        a = n + 32044
        b = (4 * a + 3) // 146097
        c = a - 146097 * b // 4
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    return 100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def convert(era, era_year, month, day, leap=False):
    """Return (year, month, day). Works for the lunisolar years 701 to 1872."""
    year = int(ERAS[era]["start_japanese"].split("-")[0]) + era_year - 1
    row = YEARS[year]
    lengths = [int(x) for x in row["month_lengths"].split()]
    leap_month = int(row["leap_month"]) if row["leap_month"] else None
    if leap and month != leap_month:
        raise ValueError(f"no leap month {month} in {era} {era_year}")
    index = month - 1 + (1 if leap or (leap_month and month > leap_month) else 0)
    if not 1 <= day <= lengths[index]:
        raise ValueError(f"this month has {lengths[index]} days")
    y, m, d = (int(x) for x in row["first_day"].split("-"))
    start = to_day_number(y, m, d, julian=(y, m, d) < (1582, 10, 15))
    return from_day_number(start + sum(lengths[:index]) + day - 1)


if __name__ == "__main__":
    era, era_year, month, day = sys.argv[1:]
    print("%04d-%02d-%02d" % convert(era, int(era_year), int(month.lstrip("閏")), int(day), leap=month.startswith("閏")))
