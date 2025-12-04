import csv, json
from utils.config import DATOS_DIR

def load_users_csv(filename="users.csv"):
    path = DATOS_DIR / filename
    rows=[]
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows

def load_api_payloads(filename="api_payloads.json"):
    path = DATOS_DIR / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)
