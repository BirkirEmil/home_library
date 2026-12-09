import csv
import json

books = "books.csv"
copies = "copies.csv"
authors = "authors.json"

with open(books, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

with open(copies, "r", newline="", encoding="utf-8")as bookFile:
    copyData = list(csv.DictReader(bookFile))

with open(authors, "r", encoding="utf-8") as authorfile:
    authorsData = json.load(authorfile)

bookList = []
copyList = []

for book in data:
    for copy in copyData:
        if int(copy["book_id"]) == int(book["id"]):
            copyList.append(int(copy["id"]))
    for author in authorsData:
        if author["Name"] == book["author"]:
            book["authorID"] = author["ID"]

    bookList.append({
        "Title": book["title"],
        "ID": int(book["id"]),
        "ISBN": int(book["isbn"]),
        "Category": book["category"],
        "Author": book["author"],
        "AuthorID": book["authorID"],
        "Year": int(book["year"]),
        "Copies": copyList
    })
    copyList = []

bookDataJSON = "bookData.json"

with open(bookDataJSON, "w", newline="", encoding="utf-8")as file:
    json.dump(bookList, file, indent=4, ensure_ascii=False)