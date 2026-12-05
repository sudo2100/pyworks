# 달력 (calendar.py)
import calendar

# 2026년 전체 달력
calendar.prcal(2026)

# 2026. 11 달력
calendar.prmonth(2026, 11)

# 날짜와 시간 - datetime.py, date.py
from datetime import datetime, date # from 모듈이름 import 모듈이름

# 현재 날짜와 시간
now = datetime.now()
print(now) #2026-11-21 14:38:57.797705

# 오늘 날짜만
today = date.today()
# today = date(2026, 11, 21)
print("오늘: ", today) # 2026-11-21

# 10. 9일 한글날 출력
the_day = date(2026, 12, 25)
print("크리스마스:", the_day) #2026-12-25

# 날짜 차이 계산
date_diff = the_day - today
print("D-Day:", date_diff.days) # date_diff의 속성