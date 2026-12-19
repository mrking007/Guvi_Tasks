"""Extract year, month, and day from a datetime object."""

from datetime import datetime

date_time = datetime.now()

print("Year:", date_time.year)
print("Month:", date_time.month)
print("Day:", date_time.day)
