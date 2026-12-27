"""Extract the year, month, and day from a datetime object with a lambda."""

from datetime import datetime

date_time = datetime.now()
extract_date_parts = lambda value: (value.year, value.month, value.day)

year, month, day = extract_date_parts(date_time)
print("Year:", year)
print("Month:", month)
print("Day:", day)
