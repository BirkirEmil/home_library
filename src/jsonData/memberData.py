import csv
import json
from datetime import date

members = "members.csv"

with open(members, "r", newline="", encoding="utf-8")as f:
    data = list(csv.DictReader(f))

membersJSON = "members.json"
dateToday = date.today().day
dateMonth = date.today().month
dateYear = date.today().year
newDate = dateToday, dateMonth, dateYear


memberList = []
for memberData in data:
    memberList.append({
        "Name": memberData["name"],
        "Phone": memberData["phone"],
        "Email": memberData["email"],
        "ID": int(memberData["id"]),
        "Loans": {
            "loanInfo": []
        }
    
    })

with open(membersJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(memberList, f, indent=4, ensure_ascii=False)