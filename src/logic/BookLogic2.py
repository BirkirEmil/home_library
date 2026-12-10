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
            if book.bookID == bookID:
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


    def registerBranch(self, newBranch):
        """Checks, sends and returns a new branch.
        
        and sends information to the data wrapper so it can make the ID,
        save the  new branch and send it to the UI layer for confirmation"""
        newBranch = newBranch

        if self._validZip(newBranch.branchZip):
            existingBranches: list[Branch] = self.dataWrapper.listBranches()
            newBranch.branchID = str(max((int(branch.branchID) for branch in existingBranches), default=0) + 1)
            return self.dataWrapper.registerBranch(newBranch)
        else:
            return newBranch


    def editBook(self, branch):
        """Recieves information about what to change, changes it and sends the changes.
        Does not need to touch the information being passed along.
        """
        branches: list[Book] = self.dataWrapper.listBooks()

        for oldBranch in branches:
            if oldBranch.bookID == int(branch.bookID):
                #if not self._validZip(branch.branchZip):
                    #raise NotFoundError("Incorrect zip code format, try again")
                return self.dataWrapper.editBook(branch)
        raise NotFoundError("ID does not exist, please try again")