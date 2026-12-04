import csv
import json

members = "members.csv"

with open(members, "r", newline="", encoding="utf-8")as f:
    data = list(csv.DictReader(f))

membersJSON = "members.json"

with open(membersJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(data, f, indent=4, ensure_ascii=False)