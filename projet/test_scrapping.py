import requests

response = requests.get("https://fr.trustpilot.com/categories/restaurants_bars", headers={"User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:143.0) Gecko/20100101 Firefox/143.0"})

print(response.content)
print(response.status_code)	