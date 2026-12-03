from data.BookData import BookData
from models.book import Book
from data.BranchData import BranchData
from data.FineData import FineData
from data.AuthorData import AuthorData
from data.BookData import BookData
from data.CategoryData import CategoryData
from data.LoanData import LoanData
from data.MemberData import MemberData
from data.PhysicalCopyData import PhysicalCopyData
from data.ReservationData import ReservationData

# from data.UserIDData import

from models import *  # Gert til að aðeins þurfi að henda inn Member eða öðru fyrir typehints


class DataWrapper:
    """The single entry point to the data layer.

    Gives the logic layer access to the systems data.
    Each method hands the work to a specific data class that handles the operations,
    so the logic does not need to do it or know how it is done.
    """

    def __init__(self) -> None:
        self.BranchData = BranchData()
        self.fineData = FineData()
        self.bookData = BookData()

    # Members
    def registerMember(self) -> Member:
        """Calls upon member and returns a newly registered member"""
        return self

    def listMembers(self) -> list[Member]:
        """Calls upon member and returns a list of registered members"""
        return self

    def infoMember(self, memberID) -> Member:
        """Calls upon member and returns info about said member"""
        mandarinuMember = Member(
            memberName="Mandarína",
            memberPhone="58-12345",
            memberEmail="mandarina@dominos.is",
            memberID=memberID,
        )
        return mandarinuMember

    def editMember(self) -> Member:
        """Calls upon member and returns edited info on member"""
        return self

    # Books
    def registerBook(self, book) -> Book:
        """Calls upon book and returns a newly registered book"""
        savedBook = self.bookData.saveBook(book)
        return savedBook

    def listBooks(self) -> list[Book]:
        """Calls upon book and returns a list of all books"""
        return self.bookData.loadBooks()

    def infoBook(self) -> Book:
        """Calls upon book and returns info about said book"""
        return self

    def editBook(self) -> Book:
        """Calls upon book and returns modified book"""
        return self

    # Copies
    def registerCopy(self) -> PhysicalCopy:
        """Calls upon PhysicalCopy and returns a newly registered copy"""
        return copyright

    def infoCopy(self) -> PhysicalCopy:
        """Calls upon PhysicalCopy and returns info about said copy"""
        return self

    def listBookCopies(self) -> list[PhysicalCopy]:
        """Calls upon PhysicalCopy and returns a list of all copies of a book"""
        return self

    # Loans
    def registerLoan(self) -> Loan:
        """Calls upon loan and returns a newly registered loan"""
        return self

    def listLoans(self) -> list[Loan]:
        """Calls upon loan and returns a list of loans"""
        return [self]

    def listLoanMember(self) -> list[Loan]:
        """Calls upon loan and returns a list of loans for a member"""
        return self

    def listLoanHistoryMember(self, memberID) -> list[Loan]:
        """Calls upon loan and returns a list of member's loan history"""
        fine = Loan(
            memberLoaned=memberID,
            copyLoaned="Harry Potter",
            loanDate=120,
            loanDueDate=150,
            returnDate=145,
        )
        unpaidFine = Loan(
            memberLoaned=memberID,
            copyLoaned="Harry Potter:2",
            loanDate=120,
            loanDueDate=150,
            returnDate=160,
        )
        return [fine, unpaidFine]

    def infoLoanCopy(self) -> Loan:
        """Calls upon loan and returns info on loaned copy"""
        return self

    def listLoanCopyHistory(self) -> list[Loan]:
        """Calls upon loan and returns a list of copy's loan history"""
        return self

    def registerReturnCopy(self) -> Loan:
        """Calls upon loan and returns a newly registered return"""
        return self

    # Reservations
    def registerReserve(self) -> Reservation:
        """Calls upon reservation and returns a newly registered reservation"""
        return self

    def listBookReserve(self) -> list[Reservation]:
        """Calls upon reservation and returns a list of reservations for a book"""
        return self

    def listMemberReserve(self) -> list[Reservation]:
        """Calls upon reservation and returns a list of reservations attatched to a member"""
        return self

    def cancelReserve(self) -> Reservation:
        """Calls upon reservation and cancels out a reservation"""
        return self

    # Fines
    def listCurrentOverdues(self) -> list[Fine]:
        """Calls upon fines and lists all overdue loans"""
        return self

    def listFinesMember(self, memberID: int) -> list[Fine]:
        """Calls upon fines and lists all fines attatched to a member"""
        return self.fineData.loadFinesMember(memberID)

    def calcFine(self) -> Fine:
        """Calls upon fines and calculates fines from day of overdue"""
        return self

    def registerFine(self) -> Fine:
        """Calls upon fines and registers a fine in the system"""
        return self

    def listPaidFines(self) -> list[Fine]:
        """Calls upon fines and lists all paid fines"""
        return self

    def payFines(self) -> Fine:
        """Calls upon fines and registers a paid fine into the data layer"""
        return self

    # Branches
    def registerBranch(self, branch) -> Branch:
        """Calls upon branch and registers a new branch"""  # wrong now
        return self.BranchData.saveNewBranch(branch)

    def listBranches(self) -> list[Branch]:
        """Calls upon branch and lists all branches"""
        return self.BranchData.loadBranches()

    def infoBranch(self, branchID) -> Branch:
        """Calls upon branch and returns info on said branches"""
        return self.BranchData.loadBranchInfo(branchID)

    def editBranch(self, branch) -> Branch:
        """Calls upon branch and returns modified info on branch"""
        return self.BranchData.updateBranch(branch)

    def listCopiesInBranch(self, branchID) -> list[Branch]:
        """Calls upon branch and lists all copies of a book in a given branch"""
        return self.BranchData.loadCopiesInBranch(branchID)

    # Author & Category
    def registerAuthor(self) -> Author:
        """Calls upon author and returns a newly registered author"""
        return self

    def editAuthor(self) -> Author:
        """Calls upon author and returns modified info on author"""
        return self

    def registerCategory(self) -> Category:
        """Calls upon category and returns a newly registered category"""
        return self

    def editCategory(self) -> Category:
        """Calls upon category and returns modified info on category"""
        return self
