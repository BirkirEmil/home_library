# models
from models.author import Author
from models.book import Book
from models.branch import Branch
from models.category import Category
from models.exceptions import LibraryError
from models.loan import Loan
from models.member import Member
from models.physicalCopy import PhysicalCopy
from models.reservation import Reservation

# data layer
from data.AuthorData import AuthorData
from data.BookData2 import BookData
from data.BranchData import BranchData
from data.CategoryData import CategoryData
from data.LoanData import LoanData
from data.MemberData import MemberData
from data.PhysicalCopyData import PhysicalCopyData
from data.ReservationData import ReservationData

# from data.UserIDData import

# from models import *  # Gert til að aðeins þurfi að henda inn Member eða öðru fyrir typehints


class DataWrapper:
    """The single entry point to the data layer.

    Gives the logic layer access to the systems data.
    Each method hands the work to a specific data class that handles the operations,
    so the logic does not need to do it or know how it is done.
    """

    def __init__(self) -> None:
        self.branchData = BranchData()
        self.bookData2 = BookData()
        self.reservationData = ReservationData()
        self.loanData = LoanData()
        self.memberData = MemberData()
        self.authorData = AuthorData()
        self.categoryData = CategoryData()
        self.copyData = PhysicalCopyData()

    # Members
    def registerMember(self, member: Member) -> Member:
        """Calls upon member and returns a newly registered member."""
        return self.memberData.saveMember(member)

    def listMembers(self) -> list[Member]:
        """Calls upon member and returns a list of registered members."""
        return self.memberData.loadMembers()

    def infoMember(self, memberID: int) -> Member:
        """Calls upon member and returns info about said member."""
        return self.memberData.loadMembers(memberID)[0]

    def editMember(self, member: Member) -> Member:
        """Calls upon member and returns edited info on member."""
        return self.memberData.updateMember(member)

    # Books
    def registerBook(self, book) -> Book:
        """Calls upon book and returns a newly registered book."""
        savedBook = self.bookData2.saveNewBook(book)
        return savedBook

    def listBooks(self) -> list[Book]:
        """Calls upon book and returns a list of all books."""
        return self.bookData2.loadBooks()

    def infoBook(self, bookID: int) -> Book | None:
        """Return the book with this ID, if it exists."""
        return self.bookData2.loadBookInfo(bookID)

    def editBook(self, newBookInfo: Book) -> bool:
        """Save changes to an existing book."""
        return self.bookData2.updateBook(newBookInfo)

    # Copies
    def saveCopy(self, copy: PhysicalCopy) -> PhysicalCopy:
        return self.copyData.saveCopy(copy)

    def updateCopy(self, copy: PhysicalCopy) -> PhysicalCopy:
        return self.copyData.updateCopy(copy)

    # def infoCopy(self) -> PhysicalCopy:
    #     """Calls upon PhysicalCopy and returns info about said copy"""
    #     return self.

    def loadCopies(self) -> list[PhysicalCopy]:
        """Calls upon PhysicalCopy and returns a list of all copies of a book"""
        return self.copyData.loadCopies()

    # Loans
    def registerLoan(self, loan: Loan) -> Loan:
        """Calls upon loan and returns a newly registered loan."""
        return self.loanData.saveLoan(loan)

    def readFile(self):
        return self.loanData.readFile()

    def listLoans(self) -> list[Loan]:
        """Calls upon loan and returns a list of loans."""
        return self.loanData.loadLoans()

    def listLoanMember(self) -> list[Loan]:
        """Calls upon loan and returns a list of loans for a member."""
        return self.loanData.loadLoans()

    def infoLoanCopy(self, copyID: int) -> list[Loan]:
        """Calls upon loan and returns info on loaned copy."""
        return self.loanData.loadLoanCopy(copyID)

    def loadLoanCopyHistory(self, copyID:int) -> list[Loan]:
        """Calls upon loan and returns a list of all loans for a copy"""
        return self.loanData.loadLoanCopyHistory(copyID)
    
    def returnCopy(self, copyID):
        """Calls upon loan and returns a list of all loans except the one with matching copyIDs"""
        return self.loanData.returnCopy(copyID)

    def listCurrentOverdues(self)-> list[Loan]:
        """Calls upon loan and returns a list of all overdue loans"""
        return self.loanData.readFile()

    # Reservations
    def registerReserve(self, reservation) -> Reservation:
        """Calls upon reservation and returns a newly registered reservation."""
        return self.reservationData.saveReserve(reservation)

    def listBookReserve(self) -> list[Reservation]:
        """Calls upon reservation and returns a list of reservations for a book."""
        return self.reservationData.loadBookReserve()

    def listMemberReserve(self) -> list[Reservation]:
        """Calls upon reservation and returns a list of reservations attatched to a member."""
        return self.reservationData.loadMemberReserve()

    def updateReserve(self, reservation) -> Reservation:
        """Calls upon reservation and cancels out a reservation."""
        return self.reservationData.updateReserve(reservation)

    def listFinesMember(self, memberFineData: int) -> list[Loan]:
        """Calls upon fines and lists all fines attatched to a member"""
        return self.fineData.loadFinesMember(memberFineData)

    # Branches
    def listBranches(self) -> list[Branch]:
        """Calls upon branch and lists all branches."""
        return self.branchData.loadBranches()

    def listCopiesInBranch(self) -> list[Branch]:
        """Calls upon branch and lists all copies of a book in a given branch."""
        return self.branchData.loadCopiesInBranch()

    def registerBranch(self, branch) -> Branch:
        """Calls upon branch and registers a new branch."""
        return self.branchData.saveNewBranch(branch)

    def editBranch(self, branch) -> Branch:
        """Calls upon branch and returns modified info on branch."""
        return self.branchData.updateBranch(branch)
    
    def saveCopytoBranch(self, copy: PhysicalCopy) -> PhysicalCopy:
        return self.branchData.saveCopytoBranch(copy)

    # Author & Category
    def registerAuthor(self, author: Author) -> Author:
        """Save and return a newly registered author."""
        return self.authorData.saveAuthor(author)

    def listAuthors(self) -> list[Author]:
        """Calls upon autors and lists all registered authors."""
        return self.authorData.loadAuthor()

    def editAuthor(self, author: Author) -> bool:
        """Update an existing author and return whether it succeeded."""
        return self.authorData.updateAuthor(author)

    def registerCategory(self, category: Category) -> Category:
        """Calls upon category and returns a newly registered category."""
        return self.categoryData.saveCategory(category)

    def listCategories(self) -> list[Category]:
        """Calls upon category and lists all registered categories."""
        return self.categoryData.loadCategory()

    def editCategory(self, currentCategoryName: str, newCategoryName: str) -> bool:
        """Calls upon category and returns modified info on category."""
        return self.categoryData.updateCategory(currentCategoryName, newCategoryName)
