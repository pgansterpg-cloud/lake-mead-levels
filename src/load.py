import json
import os 
from pathlib import Path 
from datetime import date

import psycopg
from dotenv import load_dotenv


project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root/".env")
raw_folder = project_root/"data"/"raw" 

db_url = os.getenv("DATABASE_URL")

if db_url is None:
    raise RuntimeError("DATABASE_URL not found — is .env in the project root?")

records = [] 

for file in sorted(raw_folder.glob("*.json")):
    read = file.read_text(encoding="utf-8")
    payload = json.loads(read) 
    records.extend(payload["data"])


rows = []

for r in records: 
    observed_on = date.fromisoformat(r["attributes"]["dateTime"][:10])
    elevation_ft = r["attributes"]["result"]
    rows.append((observed_on, elevation_ft))

with psycopg.connect(db_url) as conn:
    with conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO lake_mead_daily_readings AS r (observed_on, elevation_ft)
            VALUES (%s, %s)
            ON CONFLICT (observed_on) DO UPDATE SET 
                elevation_ft = EXCLUDED.elevation_ft,
                updated_at = now() 
            WHERE r.elevation_ft IS DISTINCT FROM EXCLUDED.elevation_ft
            """,
            rows,
        )



print(len(rows))
print(rows[0])
print(rows[-1])