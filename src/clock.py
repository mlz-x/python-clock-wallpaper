from datetime import datetime

def get_current_time():
    now = datetime.now()

    current_time = {
        "day": now.day,
        "month": now.month,
        "year": now.year,
        "day_of_week": now.strftime("%A"),
        "hour": now.hour,
        "minute": now.minute,
        "second": now.second,
        "day_progress": ((now.hour * 3600 + now.minute * 60 + now.second)/ 86400) * 100
    }

    return current_time
