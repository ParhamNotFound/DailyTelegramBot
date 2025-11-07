import requests
import json
url = "https://api.keybit.ir/time/"
response = requests.get(url)
data = response.json()
weekday = data["date"]["weekday"]["name"]
days_passed = data["date"]["year"]["agone"]["days"]["en"]
days_left = data["date"]["year"]["left"]["days"]["en"]
month_name = data["date"]["month"]["name"]
year_number = data["date"]["year"]["number"]["en"]
day_number = data["date"]["day"]["number"]["en"]
hour = data["time24"]["hour"]["en"]
minute = data["time24"]["minute"]["en"]
# print("روز هفته:", weekday)
# print("روزهای گذشته سال:", days_passed)
# print("روزهای مانده سال:", days_left)
# print("نام ماه:", month_name)
# print("سال:", year_number)
print(hour)