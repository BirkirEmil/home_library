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
listiAfIDs = []

for bookID in copies:
    #print(bookID["book_id"],bookID["branch_id"])
    listiAfIDs.append(float(bookID["book_id"] + "." + bookID["branch_id"]))


counter = 0

for info in branchData:
    emptyList = []
    for book in bookData:
        for copy in copies:
            if book["id"] == copy["book_id"] and copy["branch_id"] == info["id"]:
                counter += 1
                emptyList.append({
                    "Title": book["title"],
                    "Author": book["author"],
                    "ISBN": int(book["isbn"]),
                    "Category": book["category"],
                    "Year": int(book["year"]),
                    "bookID": int(copy["book_id"]),
                    "copyID": int(copy["id"])
                })

            branchDict[info["name"]] = {
                "branchID": int(info["id"]),
                "address": info["address"],
                "zip": int(info["zip_code"]),
                "books": [emptyList]
            }

branchDataJSON = "branchData.json"

with open(branchDataJSON, "w", newline="", encoding="utf-8")as f:
    json.dump(branchDict, f, indent=4, ensure_ascii=False)