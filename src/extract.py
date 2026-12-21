import requests
import argparse
from pathlib import Path
from datetime import date, timedelta
import os
from dotenv import load_dotenv

parser = argparse.ArgumentParser(description="Get Date.")
parser.add_argument("--start", required=True, type= date.fromisoformat)
parser.add_argument("--end", required=True, type= date.fromisoformat) 
args = parser.parse_args()  

url = "https://data.usbr.gov/rise/api/result"
params = {
    "itemId": 6123,
    "dateTime[after]": args.start,
    #RISE treats a bare date as midnight and readings are stamped 07:00, so the bound needs a day's headroom
    "dateTime[before]": args.end + timedelta(days=1),
    "itemsPerPage": 10000
    }
headers = {"accept": "application/vnd.api+json"}

project_root = (Path(__file__).resolve().parent.parent) 
output_folder = project_root /"data"/"raw"
output_folder.mkdir(parents=True, exist_ok=True)

page = 1 

while True: 
    params["page"] = page 
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    payload = response.json() 
    print(response.url) 

    p = output_folder / f"lake_mead_{args.start}_{args.end}_p{page}.json"

    tmp = p.with_suffix(".json.tmp")
    tmp.write_text(response.text) 
    os.replace(tmp, p) 

    if "next" not in payload["links"]:
        break
    page += 1
