import json
from models.author import Author

class AuthorData:
    def __init__(self):
        pass
    def saveAuthor(self, author):
        authors = self.loadAuthor()

        highestID = 0
        for savedAuthor in authors:
            if savedAuthor.authorID is not None and savedAuthor.authorID > highestID:
                highestID = savedAuthor.authorID

        author.authorID = highestID + 1
        authors.append(author)

        authorsToSave = []
        for savedAuthor in authors:
            authorInfo = {
                "authorID": savedAuthor.authorID,
                "authorName": savedAuthor.authorName,
                "authorYear": savedAuthor.authorYear
            }
            authorsToSave.append(authorInfo)

        with open("data_files/authors.json", "w", encoding="utf-8") as file:
            json.dump(authorsToSave, file)

        return author
    
    def updateAuthor(self):
        pass
    def loadAuthor(self):
        try:
            with open("data_files/authors.json", encoding="utf-8") as file:
                savedAuthors = json.load(file)
        except FileNotFoundError:
            return []

        authors = []
        for savedAuthor in savedAuthors:
            authors.append(Author(**savedAuthor))

        return authors
