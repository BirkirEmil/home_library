import json
from models.author import Author


class AuthorData:
    def __init__(self):
        self.authorFile = "../dataFiles/authors.json"

    def saveAuthor(self, author):
        """Returns a list of informations to fill to save author, 
        users have to fill in the authors ID, name, books and their birth year.
        The author is given a author ID and is their information is saved.  
        """
        with open(self.authorFile, "r", encoding="utf-8") as file:
            authors = json.load(file)

        highestID = 0
        for savedAuthor in authors:
            if savedAuthor["ID"] > highestID:
                highestID = savedAuthor["ID"]

        author.authorID = highestID + 1
        authors.append(
            {
                "ID": author.authorID,
                "Name": author.authorName,
                "Books": [],
                "authorYear": author.authorYear,
            }
        )

        with open(self.authorFile, "w", encoding="utf-8") as file:
            json.dump(authors, file, indent=4, ensure_ascii=False)

        return author

    def updateAuthor(self, author):
        """Updeate authors information and saves the modifications. """
        with open(self.authorFile, "r", encoding="utf-8") as file:
            authors = json.load(file)

        for savedAuthor in authors:
            if savedAuthor["ID"] == author.authorID:
                savedAuthor["Name"] = author.authorName
                break
        else:
            return False

        with open(self.authorFile, "w", encoding="utf-8") as file:
            json.dump(authors, file, indent=4, ensure_ascii=False)

        return True

    def loadAuthor(self):
        """Reads and returns athors information."""
        with open(self.authorFile, "r", encoding="utf-8") as file:
            savedAuthors = json.load(file)

        authors = []
        for savedAuthor in savedAuthors:
            author = Author(
                authorName=savedAuthor["Name"],
                authorID=savedAuthor["ID"],
                books=savedAuthor["Books"],
                authorYear=savedAuthor.get("authorYear"),
            )
            authors.append(author)

        return authors