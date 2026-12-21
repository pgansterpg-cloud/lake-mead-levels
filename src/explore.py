import json
from pathlib import Path
from datetime import date, timedelta

project_root = (Path(__file__).resolve().parent.parent) 
raw_folder = project_root/"data"/"raw" 

records = [] 

for file in sorted(raw_folder.glob("*.json")):

    read = file.read_text(encoding="utf-8")
    payload = json.loads(read) 
    records.extend(payload["data"])

dates = [] 
elevations_ft = [] 
status = set()

for r in records: 
    dates.append(r["attributes"]["dateTime"][:10])
    elevations_ft.append(r["attributes"]["result"])
    status.add(r["attributes"]["status"])

print(status)

filtered_dates = [] 
filtered_levels = [] 

for d, e in zip(dates, elevations_ft): 
    if d >= "1941-07-24":
        filtered_dates.append(d) 
        filtered_levels.append(e)

start = date.fromisoformat(min(dates))
end = date.fromisoformat(max(dates)) 

expected = set() 
d = start
while d <= end: 
    expected.add(d.isoformat())
    d += timedelta(days=1)

missing = sorted(expected - set(dates))
print(len(missing))
print(missing)  

count = 0 
for d in dates: 
    if "1935-02-02" <= d <= "1935-04-30":
        count += 1 
        
print(count) 



peak_date, peak_level = max(zip(dates, elevations_ft), key=lambda pair: pair[1])
lowest_date, lowest_level = min(zip (filtered_dates, filtered_levels), key=lambda pair: pair[1]) 

# print(f"{peak_date} Water level peak (ft) {peak_level}")
# print(f"{lowest_date} Lowest water level (ft) {lowest_level}")
# print(f"Recent Date {dates[0]} Water level (ft) {elevations_ft[0]}")
# print(f"First day {dates[-1]} Water level (ft) {elevations_ft[-1]}") 
# print(filtered_dates[-1], filtered_levels[-1])
# print(elevations_ft.count(None))



# print(len(dates)) 
# print(len(set(dates)))
# print("1935-04-30" in set(dates)) 
print(json.dumps(records[0], indent=2))