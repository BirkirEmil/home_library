import json
from models.author import Author

class AuthorData:
    def __init__(self):
        pass
    def saveAuthor(self, author):
        """Giving the athor their Author ID."""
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
    
    def updateAuthor(self, author):
        """Updating the name of an existing author."""
        authors = self.loadAuthor()

        for savedAuthor in authors:
            if savedAuthor.authorID == author.authorID:
                savedAuthor.authorName = author.authorName
                break
            else:
                return False

        with open("data_files/authors.json", "w", encoding="utf-8") as file:
            json.dump([vars(savedAuthor) for savedAuthor in authors], file)

        return True

    def loadAuthor(self):
        """Load all authors from the JSON file."""
        try:
            with open("data_files/authors.json", encoding="utf-8") as file:
                savedAuthors = json.load(file)
        except FileNotFoundError:
            return []

        authors = []
        for savedAuthor in savedAuthors:
            authors.append(Author(**savedAuthor))

        return authors
