from logic.BranchLogic import BranchLogic
from data.DataWrapper import DataWrapper
from logic.FineLogic import FineLogic
from logic.ReservationLogic import ReservationLogic
from logic.ReservationLogic import ReservationLogic

from models import *
from models.book import Book

from models.book import Book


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
        # logic classes hér

    # Members
    def registerMember(member: Member) -> Member:
        """Calls upon member data and returns newly made member data"""
        return member

    def listMembers(member: list) -> list[Member]:
        """Calls upon all members and returns a list"""
        return [member]  # should be list
    def listMembers(member: list) -> list[Member]:
        """Calls upon all members and returns a list"""
        return [member]  # should be list

    def infoMember(member: Member) -> Member:
        """Calls upon the given member and returns appropriate info"""
    def infoMember(member: Member) -> Member:
        """Calls upon the given member and returns appropriate info"""
        return member

    def editMember(member) -> Member:
        """Calls upon member and returns newly modified member data"""
    def editMember(member) -> Member:
        """Calls upon member and returns newly modified member data"""
        return member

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
    def infoBook(book) -> Book:
        """Calls upon book and returns info about said book"""
        return book

    def editBook(book) -> Book:
        """Calls upon book and returns newly modified book data"""
    def editBook(book) -> Book:
        """Calls upon book and returns newly modified book data"""
        return book

    def registerCopy(copy) -> PhysicalCopy:
        """Calls upon physicalCopy and returns a newly registered physical copy"""
    def registerCopy(copy) -> PhysicalCopy:
        """Calls upon physicalCopy and returns a newly registered physical copy"""
        return copy

    def listBookCopies(copy) -> list[PhysicalCopy]:
        """Calls upon copy and returns a list of copy of a book"""
    def listBookCopies(copy) -> list[PhysicalCopy]:
        """Calls upon copy and returns a list of copy of a book"""
        return [copy]

    # Loans
    def registerLoan(loan) -> Loan:
        """Calls upon loan and registers a new loan"""
    # Loans
    def registerLoan(loan) -> Loan:
        """Calls upon loan and registers a new loan"""
        return loan

    def listLoans(loan) -> list[Loan]:
        """Calls upon loan and returns a list of all current loans"""
        """Calls upon loan and returns a list of all current loans"""
        return [loan]

    def listLoanMember(loan) -> list[Loan]:
        """Calls upon loan and returns a list of all member's current loan"""
    def listLoanMember(loan) -> list[Loan]:
        """Calls upon loan and returns a list of all member's current loan"""
        return [loan]

    def listLoanHistoryMember(loan) -> list[Loan]:
        """Calls upon loan and returns a list of member's loan history"""
    def listLoanHistoryMember(loan) -> list[Loan]:
        """Calls upon loan and returns a list of member's loan history"""
        return [loan]

    def infoLoanCopy(loan) -> Loan:
        """Calls upon loan and returns info loaned copy"""
    def infoLoanCopy(loan) -> Loan:
        """Calls upon loan and returns info loaned copy"""
        return loan

    def listLoanCopyHistory(loan) -> list[Loan]:
        """Calls upon loan and returns copy's loan history"""
    def listLoanCopyHistory(loan) -> list[Loan]:
        """Calls upon loan and returns copy's loan history"""
        return loan

    def registerReturnCopy(loan) -> Loan:
        """Calls upon loan and registers new return for copy"""
    def registerReturnCopy(loan) -> Loan:
        """Calls upon loan and registers new return for copy"""
        return loan

    # Reservations
    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        """Calls reservation and registers new reservation for book"""
        return self.reservationLogic.registerReserve(memberID, bookID)
    # Reservations
    def registerReserve(self, memberID: int, bookID: int) -> Reservation:
        """Calls reservation and registers new reservation for book"""
        return self.reservationLogic.registerReserve(memberID, bookID)

    def listBookReserve(reservation) -> list[Reservation]:
        """Calls reservation and returns a list of reservations made for a book"""
    def listBookReserve(reservation) -> list[Reservation]:
        """Calls reservation and returns a list of reservations made for a book"""
        return [Reservation]

    def listMemberReserve(reservation) -> list[Reservation]:
        """Calls reservation and returns a list of reservation for a member"""
    def listMemberReserve(reservation) -> list[Reservation]:
        """Calls reservation and returns a list of reservation for a member"""
        return reservation

    def cancelReserve(reservation) -> Reservation:
        """Calls reservation and cancels reservation for a member"""
    def cancelReserve(reservation) -> Reservation:
        """Calls reservation and cancels reservation for a member"""
        return reservation

    # Fines
    def listCurrentOverdues(fine) -> list[Fine]:
        """Calls fine and returns a list of all current overdue's and fines"""
    # Fines
    def listCurrentOverdues(fine) -> list[Fine]:
        """Calls fine and returns a list of all current overdue's and fines"""
        return [fine]

    def listFinesMember(self, memberID: int) -> list[Fine]:
        """Calls fine and returns a list of fines for a member"""
    def listFinesMember(self, memberID: int) -> list[Fine]:
        """Calls fine and returns a list of fines for a member"""
        return self.fineLogic.listFinesMember(memberID)

    def listPaidFines(fine) -> list[Fine]:
        """Calls fine and returns a list of all paid fines"""
    def listPaidFines(fine) -> list[Fine]:
        """Calls fine and returns a list of all paid fines"""
        return [fine]

    def calcFine(self,memberID)-> int:
        return memberID

    def payFines(fine) -> Fine:
        """Calls fine and returns a paid fine"""
    def payFines(fine) -> Fine:
        """Calls fine and returns a paid fine"""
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
    def expentions(exceptions) -> Exceptions:
        return exceptions

