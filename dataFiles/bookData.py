import csv
import json

books = "books.csv"
authors = "authors.json"

with open(books, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

with open(authors, "r", encoding="utf-8") as authorfile:
    authorsData = json.load(authorfile)

bookList = []

for book in data:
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
        "Year": int(book["year"])
    })

bookDataJSON = "bookData.json"

with open(bookDataJSON, "w", newline="", encoding="utf-8")as file:
    json.dump(bookList, file, indent=4, ensure_ascii=False)