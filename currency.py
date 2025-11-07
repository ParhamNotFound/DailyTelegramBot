import requests
import json
url = "http://api.navasan.tech/latest/?api_key=free3J7UlmrEof6Ak5fQvxPb5Fsp2gyR"
response = requests.get(url)
data = response.json()
Dprice = data["usd_usdt"]["value"]
Gold = data["18ayar"]["value"]
print(Gold)