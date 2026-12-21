import os 
from dotenv import load_dotenv
from pathlib import Path 

project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root/".env")

db_url = os.getenv("DATABASE_URL")