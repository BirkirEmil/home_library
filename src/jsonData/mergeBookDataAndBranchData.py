import json

branchData = "branchData.json"
bookData = "bookData.json"
combineData = "combinedData.json"

with open(branchData, "r", newline="", encoding="utf-8")as f:
    branchDataLoad = json.load(f)

with open(bookData, "r", newline="", encoding="utf-8")as f:
    bookDataLoad = json.load(f)


books = []

for branchName, branch in branchDataLoad.items():
    for book in bookDataLoad:
        if book["branchID"] == branch["branchID"]:
            books.append({
                "address": branch["address"],
                "zip": branch["zip"],

                "Title": book["Title"],
                "Author":book["Author"],
                "ISBN":int(book["ISBN"]),
                "Category":book["Category"],
                "Year":int(book["Year"]),
                "bookID":int(book["bookID"]),
            })

with open(combineData, "w", newline="", encoding="utf-8")as f:
    json.dump(books, f, indent=4, ensure_ascii=False)