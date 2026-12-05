import csv
import json

books = "books.csv"

with open(books, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

booksJSON = "books.json"

with open(booksJSON, "w", newline="", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)