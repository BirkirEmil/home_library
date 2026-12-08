import csv
import json

books = "jsonData/books.csv"


with open(books, "r", newline="", encoding="utf-8")as f:
    bookData = list(csv.DictReader(f))


authorList = []
for i in bookData:
    if i["author"] in authorList:
        continue
    else:
        authorList.append(i["author"])

counter = 1
jsonFormat = []
for i in authorList:
    tempListi = []
    for j in bookData:
        if i == j["author"]:
            print(j["title"])
            tempListi.append(j["title"])
            print(tempListi)
    jsonFormat.append({
        "Name": i,
        "ID": counter,
        "Books": tempListi
    })
    counter += 1
    tempListi = []

jsonFile = "jsonData/authors.json"

with open(jsonFile, "w", newline="", encoding="utf-8")as f:
    json.dump(jsonFormat, f, indent=4, ensure_ascii=False)



            

    