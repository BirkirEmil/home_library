# Models, only for typing
from models.author import Author
from models.book import Book
from models.branch import Branch
from models.category import Category
from models.exceptions import LibraryError, QuitInput
from models.fine import Fine
from models.loan import Loan
from models.member import Member
from models.physicalCopy import PhysicalCopy
from models.reservation import Reservation


# Logic Layer
from logic.BookLogic import BookLogic
from logic.BranchLogic import BranchLogic
from logic.CategoryLogic import CategoryLogic
from logic.FineLogic import FineLogic
from logic.LoanLogic import LoanLogic
from logic.MemberLogic import MemberLogic
from logic.PhysicalCopyLogic import PhysicalCopyLogic
from logic.ReservationLogic import ReservationLogic
# from logic.UserIDLogic import ...

# DataWrapper
from data.DataWrapper import DataWrapper



class LogicWrapper:
    """The single entry point to the logic layer.

    Gives the UI layer access to the systems logic.

    Gives the UI layer access to the systems logic.
    Each method hands the work to a specific logic class that handles the operations,
    so the UI does not need to know how it is done.
    """


    def __init__(self) -> None:
        self.datawrapper = DataWrapper()
        self.branchLogic = BranchLogic(self.datawrapper)
        self.fineLogic = FineLogic(self.datawrapper)
        self.reservationLogic = ReservationLogic(self.datawrapper)
        self.loanLogic = LoanLogic(self.datawrapper)
        self.memberLogic = MemberLogic(self.datawrapper)
        # logic classes hér

    # Members
    def registerMember(self, member: Member) -> Member:
        """Calls upon member data and returns newly made member data"""
        return self.memberLogic.registerMember(member)

    def listMembers(self) -> list[Member]:
        """Calls upon all members and returns a list"""
        return self.memberLogic.listMembers()

    def infoMember(self, memberID: int) -> Member:
        """Calls upon the given member and returns appropriate info"""
        return self.memberLogic.infoMember(memberID)

    def editMember(self, member: Member) -> Member:
        """Calls upon member and returns newly modified member data"""
        return self.memberLogic.editMember(member)

    def existsMemberIDMember(self, memberID: int):
        return self.loanLogic.existsMemberIDLoan(memberID)

    # Books
    def registerBook(self, book):
        """Calls upon book and returns newly made book data"""
        from logic.BookLogic import BookLogic

        bookLogic = BookLogic(self.datawrapper)
        savedBook = bookLogic.registerBook(book)
        return savedBook

    def listBook(self) -> list[Book]:
        """Calls upon book and returns list of books"""
        from logic.BookLogic import BookLogic

        bookLogic = BookLogic(self.datawrapper)
        return bookLogic.listBooks()

    def infoBook(book) -> Book:
        """Calls upon book and returns info about said book"""
        return book

    def editBook(book) -> Book:
        """Calls upon book and returns newly modified book data"""
        return book
    
    def registerCopy(copy) -> PhysicalCopy:
        """Calls upon physicalCopy and returns a newly registered physical copy"""
        return copy

    def listBookCopies(copy) -> list[PhysicalCopy]:
        """Calls upon copy and returns a list of copy of a book"""
        return [copy]

    # Loans
    def registerLoan(self, loan) -> Loan:
        """Calls upon loan and registers a new loan"""
        return self.loanLogic.registerLoan(loan)

    def listLoans(self) -> list[Loan]:
        """Calls upon loan and returns a list of all current loans"""
        return self.loanLogic.listLoans()

    def listLoanMember(self, memberID: int) -> list[Loan]:
        """Calls upon loan and returns a list of all member's current loan"""
        return self.loanLogic.listLoanMember(memberID)

    def infoLoanCopy(self, copyID: int) -> Loan:
        """Calls upon loan and returns info loaned copy"""
        return self.loanLogic.infoLoanCopy(copyID)

    def registerReturnCopy(self, copyID: int) -> Loan:
        """Calls upon loan and registers new return for copy"""
        return self.loanLogic.registerReturnCopy(copyID)

    def existsMemberIDLoan(self, memberID: int):
        return self.loanLogic.existsMemberIDLoan(memberID)

    def existsCopyIDLoan(self, copyID: int):
        return self.loanLogic.existsCopyIDLoan(copyID)

    # Reservations
    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        '''Calls reservation and registers new reservation for book'''
        return self.reservationLogic.registerReserve(memberID, bookID)

    def listBookReserve(self, bookID: int) -> list[Reservation]:
        '''Calls reservation and returns a list of reservations made for a book'''
        return self.reservationLogic.listBookReserve(bookID)

    def listMemberReserve(self, memberID: int) -> list[Reservation]:
        '''Calls reservation and returns a list of reservation for a member'''
        return self.reservationLogic.listMemberReserve(memberID)

    def cancelReserve(self, memberID: int, bookID: int) -> Reservation:
        '''Calls reservation and cancels reservation for a member'''
        return self.reservationLogic.cancelReserve(memberID, bookID)

    # Fines
    def listCurrentOverdues(fine) -> list[Fine]:
        """Calls fine and returns a list of all current overdue's and fines"""
        return [fine]

    def listFinesMember(self, memberID: int) -> list[Fine]:
        """Calls fine and returns a list of fines for a member"""
        return self.fineLogic.listFinesMember(memberID)

    def listPaidFines(fine) -> list[Fine]:
        """Calls fine and returns a list of all paid fines"""
        return [fine]

    def calcFine(self,memberID)-> int:
        return self.fineLogic.calcFine(memberID)

    def payFines(fine) -> Fine:
        return fine

    # Branches
    def registerBranch(self, branch) -> Branch:
        """Calls branch and returns a newly registered branch"""

        return self.branchLogic.registerBranch(branch)

    def listBranches(self) -> list[Branch]:
        """Calls branch and returns a list of branches"""
        return self.branchLogic.listBranches()

    def infoBranch(self, branchID) -> Branch:
        """Calls branch and returns information on said branch"""
        return self.branchLogic.infoBranch(branchID)

    def editBranch(self, branch) -> Branch:
        """Calls branch and returns a modified branch"""
        return self.branchLogic.editBranch(branch)

    def listCopiesInBranch(self, branchID) -> list[Branch]:
        """Calls upon copy and returns a list of physicalCopies in a given branch"""
        return self.branchLogic.listCopiesInBranch(branchID)

    # Categories & Authors
    def registerCategory(category) -> Category:
        """Calls category and returns a newly registered category"""
    # Categories & Authors
    def registerCategory(category) -> Category:
        """Calls category and returns a newly registered category"""
        return category

    def editCategory(category) -> Category:
        """Calls category and returns a modified category"""
    def editCategory(category) -> Category:
        """Calls category and returns a modified category"""
        return category

    def registerAuthor(author) -> Author:
        """Calls author and returns a newly registered author"""
    def registerAuthor(author) -> Author:
        """Calls author and returns a newly registered author"""
        return author

    def editAuthor(author) -> Author:
        """Calls author and returns a modified author"""
    def editAuthor(author) -> Author:
        """Calls author and returns a modified author"""
        return author

    def expentions(exceptions) -> Exceptions:
        return exceptions

