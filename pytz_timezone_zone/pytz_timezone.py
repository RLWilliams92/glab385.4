import pytz
from datetime import datetime
# dt = the date/time
# from tz = from current time zone
# to_tz = to current timezone
def convert_time_zone(dt, from_tz, to_tz):
    
    from_tz = pytz.timezone(from_tz)
    to_tz = pytz.timezone(to_tz)

    df = df.replace(tzinfo=from_tz)

    dt = dt.astimezone(to_tz)

    return dt



today_datetime = datetime(2023, 1, 1, 12, 30, 45)

from_timezone = 'US/Eastern'
to_timezone = "Australia/Melbourne"

converted_time = convert_time_zone(today_datetime, from_timezone, to_timezone)

print(converted_time)