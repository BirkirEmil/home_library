import csv
import json

branches = "branches.csv"
books = "books.csv"
copies = "copies.csv"

with open(branches, "r", newline="", encoding="utf-8")as f:
    branchData = list(csv.DictReader(f))

with open(books, "r", newline="", encoding="utf-8")as f:
    bookData = list(csv.DictReader(f))

with open(copies, "r", newline="", encoding="utf-8")as f:
    copies = list(csv.DictReader(f))


branchDict = {}

for i in branchData:
    emptyList = []

    for j in bookData:
        for l in copies:
            if j["id"] == l["book_id"] and l["branch_id"] == i["id"]:
                emptyList.append({
                    "Title": j["title"],
                    "Author": j["author"],
                    "ISBN": int(j["isbn"]),
                    "Category": j["category"],
                    "Year": int(j["year"]),
                    "bookID": int(l["book_id"]),
                    "branchID": int(l["branch_id"])
                })

            branchDict[i["name"]] = {
                "branchID": int(i["id"]),
                "address": i["address"],
                "zip": int(i["zip_code"]),
                "books": [emptyList]
            }

branchDataJSON = "branchData.json"

with open(branchDataJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(branchDict, f, indent=4, ensure_ascii=False)