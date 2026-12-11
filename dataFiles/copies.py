import csv
import json

books = "books.csv"
copies = "copies.csv"

with open(books, "r", newline="", encoding="utf-8") as file:
    bookData = list(csv.DictReader(file))

with open(copies, "r", newline="", encoding="utf-8")as bookFile:
    copyData = list(csv.DictReader(bookFile))

copyList = []

for copy in copyData:
    for book in bookData:
        if int(copy["book_id"]) == int(book["id"]):
            copyList.append({
                "copyID": copy["id"],
                "bookID": copy["book_id"],
                "branchID": copy["branch_id"],
                "copyTitle": book["title"],
                "copyStatus": "available",
    })


copyDataJSON = "copies.json"

with open(copyDataJSON, "w", newline="", encoding="utf-8")as file:
    json.dump(copyList, file, indent=4, ensure_ascii=False)