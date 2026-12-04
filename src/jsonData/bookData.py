import json
import csv

books = "books.csv"
copies = "copies.csv"

jsonBookData = "bookData.json"
jsonActualData = "branchData.json"


with open(books, "r", newline="", encoding="utf-8")as f:
    bookData = list(csv.DictReader(f))

with open(copies, "r", newline="", encoding="utf-8")as f:
    copies = list(csv.DictReader(f))


emptyList = []

for i in bookData:
    for j in copies:
        if i["id"] == j["book_id"]:
            emptyList.append({
                "Title":i["title"],
                "Author":i["author"],
                "ISBN":int(i["isbn"]),
                "Category":i["category"],
                "Year":int(i["year"]),
                "bookID":int(j["book_id"]),
                "branchID":int(j["branch_id"])
                })

with open(jsonBookData, "w", newline="", encoding="utf-8")as f:
    json.dump(emptyList, f, ensure_ascii=False, indent=4)
