import csv
import json

branches = "branches.csv"
branchDataJSON = "branchData.json"

with open(branches, "r", newline="", encoding="utf-8")as f:
    branchData = list(csv.DictReader(f))


branchDict = {}

for i in branchData:
    branchDict[i["name"]] = {
        "branchID": int(i["id"]),
        "address": i["address"],
        "zip": int(i["zip_code"])
    }

with open(branchDataJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(branchDict, f, indent=4, ensure_ascii=False)