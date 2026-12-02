from datetime import datetime
from zoneinfo import ZoneInfo
time_now = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))
iso_year, week, _ = time_now.isocalendar()

print(iso_year, week)