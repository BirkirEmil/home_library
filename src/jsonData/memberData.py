import csv
import json

members = "members.csv"

with open(members, "r", newline="", encoding="utf-8")as f:
    data = list(csv.DictReader(f))

for i in data:
    print(i)

