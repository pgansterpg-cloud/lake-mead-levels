import requests
from pathlib import Path

url = "https://data.usbr.gov/rise/api/result"
params = {
    "itemId": 6123,
    "dateTime[after]": "1935-02-02",
    "dateTime[before]": "1935-04-30",
    "itemsPerPage": 25
    }
headers = {"accept": "application/vnd.api+json"}
response = requests.get(url, params=params, headers=headers)

print(response.status_code) 
print(response.url) 

p = Path("data/raw") / "response.json"
p.write_text(response.text)