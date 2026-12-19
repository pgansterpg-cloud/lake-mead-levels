import requests
import argparse
from pathlib import Path
from datetime import date
import os

parser = argparse.ArgumentParser(description="Get Date.")
parser.add_argument("--start", required=True, type= date.fromisoformat)
parser.add_argument("--end", required=True, type= date.fromisoformat) 
args = parser.parse_args()  

url = "https://data.usbr.gov/rise/api/result"
params = {
    "itemId": 6123,
    "dateTime[after]": args.start,
    "dateTime[before]": args.end,
    "itemsPerPage": 25
    }
headers = {"accept": "application/vnd.api+json"}
response = requests.get(url, params=params, headers=headers)
response.raise_for_status()

print(response.status_code) 
print(response.url) 

project_root = (Path(__file__).resolve().parent.parent) 
output_folder = project_root /"data"/"raw"
output_folder.mkdir(parents=True, exist_ok=True)

p = output_folder / f"lake_mead_{args.start}_{args.end}.json"

tmp = p.with_suffix(".json.tmp")
tmp.write_text(response.text) 
os.replace(tmp, p) 