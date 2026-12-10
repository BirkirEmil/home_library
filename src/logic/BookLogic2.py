from models.book import Book
from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError

from data.DataWrapper import DataWrapper as DataWrapper_Type_hint # for type hints only


class BookLogic:
    def __init__(self, dataWrapper):
        self.dataWrapper = dataWrapper

    def _validZip(self, branchZip) -> bool:
        """Checks if Zip code conforms to the Icelandic standard"""
        return len(str(branchZip)) == 3 and str(branchZip).isdigit()


    def listBooks(self):
        """Gets and returns information about all branches.
        Does not need to touch the information being passed along.
        """

        return self.dataWrapper.listBooks()


    def infoBook(self, bookID):
        """Gets a list with information about all branches.
        Goes through the list of branches, finds the right one and returns it.
        """
        branches: list[Book] = self.dataWrapper.listBooks()

        for book in branches:
            if book.bookID == int(bookID):
                return book

        raise NotFoundError("ID does not exist, please try again")


    def listBookCopies(self, bookID: int) -> list[PhysicalCopy]:
        """Gets information about all copies of a book and returns them in a list
        """
        #skilar bara lista af copyIDs, ef við viljum meiri gögn, finna undir branches
        #eða búa til copies.json (með status, copyLoc etc.)
        allBooks: list[Book] = self.dataWrapper.listBooks()
        copies = []
        for book in allBooks:

            if  book.bookID == bookID:
                copies.append(book.copies)
                break
        return copies


    def registerBook(self, newBranch):
        """Checks, sends and returns a new branch.

        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation"""
        newBranch = newBranch

       
        existingBranches: list[Branch] = self.dataWrapper.listBooks()
        existingAuthors: list[Author] = self.dataWrapper.listAuthors()
        newBranch.bookID = str(max((int(branch.bookID) for branch in existingBranches), default=0) + 1)
        newBranch.authorID = str(max((int(branch.authorID) for branch in existingAuthors), default=0) + 1)
        return self.dataWrapper.registerBook(newBranch)
     


    def editBook(self, book):
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along.
        """
        for oldBook in self.dataWrapper.listBooks():
            if oldBook.bookID == int(book.bookID):
                return self.dataWrapper.editBook(oldBook.bookID, book)
        raise NotFoundError("ID does not exist, please try again")
    
    def registerCopy(self, bookID: int, branchID:int) -> PhysicalCopy:
        books = self.dataWrapper.listBooks()
        highestCopyID = 1
        for book in books:
            for ID in book.copies:
                if highestCopyID < ID:
                    highestCopyID = ID
        for book in books:
            if book.bookID == bookID:
                book.copies.append(highestCopyID)
                newCopyTitle = book.bookTitle
                self.dataWrapper.editBook(bookID, book)
                break
        copy = PhysicalCopy(
            bookID= bookID,
            branchID= branchID,
            copyID= highestCopyID,
            copyStatus= PhysicalCopy.AVAILABLE,
            copyTitle= newCopyTitle,
        )
        self.dataWrapper.saveCopytoBranch(copy)
        # branches = self.dataWrapper.listBranches()
        # for branch in branches:
        #     if branch.branchID == branchID:
        #         branch.books.append(copy)
        #         self.dataWrapper.editBranch(branch)
        #         break
                



