import requests
import json

url = "https://www.meteosource.com/api/v1/free/point?place_id=semnan&sections=daily&timezone=auto&language=en&units=metric&key=p369m7e3xvyi67zrr43herc06ibmmvdabdlwum1t"
response = requests.get(url)

data = response.json()
    
    # داده امروز
today = data['daily']['data'][0]
    
weather = today['all_day']['weather']
temp = today['all_day']['temperature']
temp_min = today['all_day']['temperature_min']
temp_max = today['all_day']['temperature_max']
# print(f"تاریخ: {date}")
# print(f"وضعیت هوا: {weather}")
# print(f"دمای متوسط: {temp} °C")
# print(f"دمای حداقل: {temp_min} °C")
# print(f"دمای حداکثر: {temp_max} °C")

print(f"خطا در دریافت داده: {response.status_code}")
