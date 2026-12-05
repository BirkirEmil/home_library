import csv
import json

members = "members.csv"

with open(members, "r", newline="", encoding="utf-8")as f:
    data = list(csv.DictReader(f))

membersJSON = "members.json"


memberList = []
for memberData in data:
    memberList.append({
        "Name": memberData["name"],
        "Phone": memberData["phone"],
        "Email": memberData["email"],
        "ID": memberData["id"],
        "Loans": [] 
    })
    

print(memberList)

with open(membersJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(memberList, f, indent=4, ensure_ascii=False)