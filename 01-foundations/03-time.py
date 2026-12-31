"""The Cosmos in Code: Chapter 1, Foundations

Section: Counting time
"""

# %%
def julian_date(year, month, day, hour=0.0):
    """Julian Date of a date of the Gregorian calendar."""
    if month <= 2:
        year -= 1
        month += 12
    a = year // 100
    b = 2 - a + a // 4
    return (int(365.25 * (year + 4716)) + int(30.6001 * (month + 1))
            + day + hour / 24 + b - 1524.5)

jd = julian_date(2000, 1, 1, 12)
print(f'2000-01-01 12:00  JD = {jd:.4f}')

jd = julian_date(2026, 12, 18, 21.5)
print(f'2026-12-18 21:30  JD = {jd:.4f}  MJD = {jd - 2400000.5:.4f}')
print(f'Days since J2000.0: {jd - 2451545.0:.4f}')
print(f'Julian years since J2000.0: {(jd - 2451545.0) / 365.25:.4f}')
