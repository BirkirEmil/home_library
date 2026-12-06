import csv
import json
#DON'T RUN, IT WILL WIPE RESERVATIONS IN BOOKDATA.JSON
books = "books.csv"

with open(books, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))


resDict = {}

for book in data:
    emptyList = []
    resDict[book["id"]] = {
        "Title": book["title"],
        "ISBN": int(book["isbn"]),
        "Category": book["category"],
        "Author": book["author"],
        "Year": int(book["year"]),
        "reservations": emptyList
    }

bookDataJSON = "bookData.json"
with open(bookDataJSON, "w", newline="", encoding="utf-8")as file:
    json.dump([resDict], file, indent=4, ensure_ascii=False)