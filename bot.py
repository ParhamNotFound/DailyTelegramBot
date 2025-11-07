
import telebot
import requests
from datetime import datetime
import pytz
import time

# --------- تنظیم توکن ----------
TOKEN = "8510339484:AAHMllLtgtQptpjE99ekSftD24wil63JqVs"
bot = telebot.TeleBot(TOKEN)

# --------- تابع گرفتن داده‌ها ----------
def get_weather():
    # داده‌ها از API یا فایل weather.py
    temp = 25
    temp_min = 20
    temp_max = 28
    return temp, temp_min, temp_max

def get_currency():
    # داده‌ها از API یا فایل currency.py
    Dprice = 55300
    Gold = 3200000
    return Dprice, Gold

# --------- تابع ارسال پیام ----------
def send_daily_message():
    temp, temp_min, temp_max = get_weather()
    Dprice, Gold = get_currency()

    text = f"""
سلام حاجی 😎
امروز وضعیت سمنان:
🌡 دما: {temp}℃
❄️ حداقل: {temp_min}℃
🌄 حداکثر: {temp_max}℃
💵 دلار: {Dprice} تومان
💰 طلا: {Gold} تومان
"""
    bot.send_message(-1001350401038, text)
    print("✅ پیام ساعت ۱۸ ارسال شد!")

# --------- بررسی زمان تهران ----------
def check_time():
    tehran_tz = pytz.timezone("Asia/Tehran")
    now = datetime.now(tehran_tz)
    # ساعت و دقیقه برای ارسال پیام: 18:00
    return now.hour == 6 and now.minute == 0

# --------- حلقه اصلی ----------
print("⏳ ربات فعال، منتظر ساعت 6 به وقت تهران...")

already_sent = False  # جلوگیری از ارسال چندباره در همان دقیقه

while True:
    if check_time():
        if not already_sent:
            send_daily_message()
            already_sent = True
    else:
        already_sent = False  # وقتی ساعت از 18 گذشت، فلگ رو ریست می‌کنیم
    time.sleep(20)  # هر 20 ثانیه بررسی می‌کنه
