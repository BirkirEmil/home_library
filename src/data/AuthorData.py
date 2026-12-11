from data.Helper import Helpers
from models.author import Author


class AuthorData:
    """Saves author information to author file and retrieves information and returns to logic layer"""

    def __init__(self) -> None:
        self.helpers = Helpers()
        self.authorFile = "authors.json"

    def saveAuthor(self, author: Author) -> Author:
        """Returns a list of informations to fill to save author,
        users have to fill in the authors ID, name, books and their birth year.
        The author is given a author ID and is their information is saved.
        """
        authors = self.helpers._readFile(self.authorFile)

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

        self.helpers._writeFile(self.authorFile, authors)
        return author

    def updateAuthor(self, author: Author) -> bool:
        """Updeate authors information and saves the modifications."""
        authors = self.helpers._readFile(self.authorFile)

        for savedAuthor in authors:
            if savedAuthor["ID"] == author.authorID:
                savedAuthor["Name"] = author.authorName
                break
        else:
            return False

        self.helpers._writeFile(self.authorFile, authors)

        return True

    def loadAuthor(self) -> list[Author]:
        """Reads and returns athors information."""
        savedAuthors = self.helpers._readFile(self.authorFile)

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