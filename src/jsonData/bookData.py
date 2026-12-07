import csv
import json
#DON'T RUN, IT WILL WIPE RESERVATIONS IN BOOKDATA.JSON
books = "books.csv"
copies = "copies.csv"

with open(books, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

with open(copies, "r", newline="", encoding="utf-8")as bookFile:
    copyData = list(csv.DictReader(bookFile))
    

resList = []
copyList = []

for book in data:
    for copy in copyData:
        if int(copy["book_id"]) == int(book["id"]):
            copyList.append(int(copy["id"]))

    resList.append({
        "Title": book["title"],
        "ID": int(book["id"]),
        "ISBN": int(book["isbn"]),
        "Category": book["category"],
        "Author": book["author"],
        "Year": int(book["year"]),
        "Copies": copyList,
        "reservations": []
    })
    copyList = []

bookDataJSON = "bookData.json"

with open(bookDataJSON, "w", newline="", encoding="utf-8")as file:
    json.dump(resList, file, indent=4, ensure_ascii=False)