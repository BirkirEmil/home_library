# Models, only for typing
from models.author import Author
from models.book import Book
from models.branch import Branch
from models.category import Category
from models.fine import Fine
from models.loan import Loan
from models.member import Member
from models.physicalCopy import PhysicalCopy
from models.reservation import Reservation

# Logic Layer
from logic.BookLogic2 import BookLogic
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
        self.bookLogic2 = BookLogic(self.datawrapper)
        self.memberLogic = MemberLogic(self.datawrapper)
        self.branchLogic = BranchLogic(self.datawrapper)
        self.fineLogic = FineLogic(self.datawrapper)
        self.reservationLogic = ReservationLogic(self.datawrapper, self.bookLogic2, self.memberLogic)
        self.loanLogic = LoanLogic(self.datawrapper)
        self.categoryLogic = CategoryLogic(self.datawrapper)
        self.copyLogic = PhysicalCopyLogic(self.datawrapper, self.bookLogic2)
        # logic classes hér

    # Members
    def registerMember(self, member: Member) -> Member:
        """Calls upon member data and returns newly made member data."""
        return self.memberLogic.registerMember(member)

    def listMembers(self) -> list[Member]:
        """Calls upon member and returns a list of all members."""
        return self.memberLogic.listMembers()

    def infoMember(self, memberID: str) -> Member:
        """Calls upon member and returns info on a particular member."""
        return self.memberLogic.infoMember(memberID)

    def editMember(self, member: Member) -> Member:
        """Calls upon member and returns newly modified member data."""
        return self.memberLogic.editMember(member)

    # def existsMemberIDMember(self, memberID: str):
    #     """Checks if a member with the given ID already exists."""
    #     return self.memberLogic.existsMemberIDMember(memberID)

    # Books
    def registerBook(self, book: Book) -> Book:
        """Calls upon book and returns newly made book data."""
        return self.bookLogic2.registerBook(book)

    def listBook(self) -> list[Book]:
        """Calls upon book and returns list of books."""
        return self.bookLogic2.listBooks()

    def infoBook(self, bookID: str) -> Book:
        """Calls upon book and returns info about said book."""
        return self.bookLogic2.infoBook(bookID)

    def editBook(self, book: Book) -> Book:
        """Calls upon book and returns newly modified book data."""
        return self.bookLogic2.editBook(book)

    # Copies
    def registerCopy(self, bookID: str, branchID: str) -> PhysicalCopy:
        """Calls upon physicalcopy and registers a new copy of a book"""
        return self.copyLogic.registerCopy(bookID, branchID)

    def listBookCopies(self, bookID: str) -> list[PhysicalCopy]:
        """Calls upon physical copy and lists copies of a particular book"""
        return self.copyLogic.listBookCopies(bookID)

    # Loans
    def registerLoan(self, memberID: str, copyID:str) -> Loan| str | None:
        """Calls upon loan and registers a new loan."""
        return self.loanLogic.registerLoan(memberID, copyID)

    def listLoans(self) -> list[Loan]:
        """Calls upon loan and returns a list of all current loans."""
        return self.loanLogic.listLoans()

    def listLoanMember(self, memberID: str) -> list[Loan]:
        """Calls upon loan and returns a list of all member's current loans."""
        return self.loanLogic.listLoanMember(memberID)

    def infoLoanCopy(self, copyID: str) -> Loan| None:
        """Calls upon loan and returns info on a loaned copy."""
        return self.loanLogic.infoLoanCopy(copyID)

    def registerReturnCopy(self, copyID: str) -> str:
        """Calls upon loan and registers the return of a copy."""
        return self.loanLogic.registerReturnCopy(copyID)

    def listCurrentOverdues(self)-> list[Loan]:
        """Calls upon loan and returns a list of all current loans that are overdue."""
        return self.loanLogic.listCurrentOverdues()
    
    # Reservations
    def registerReserve(self, memberID: str, bookID: str) -> Reservation:
        """Calls reservation and registers a new reservation for book."""
        return self.reservationLogic.registerReserve(memberID, bookID)

    def listBookReserve(self, bookID: str) -> list[Reservation]:
        """Calls reservation and returns a list of reservations made for a book."""
        return self.reservationLogic.listBookReserve(bookID)

    def listMemberReserve(self, memberID: str) -> list[Reservation]:
        """Calls reservation and returns a list of reservations for a member."""
        return self.reservationLogic.listMemberReserve(memberID)

    def cancelReserve(self, memberID: str, bookID: str) -> Reservation:
        """Calls reservation and cancels a reservation for a member."""
        return self.reservationLogic.cancelReserve(memberID, bookID)

    def notifyCopyAvailable(self, bookID: str) -> Reservation | None:
        """Sets an expiration date for the first waiting reservation when a copy becomes available."""
        return self.reservationLogic.notifyCopyAvailable(bookID)

    # Fines
    def listCurrentOverdues(fine) -> list[Fine]:
        """Calls fine and returns a list of all current overdues and fines."""
        return fine

    def listFinesMember(self, memberID: str) -> list[Fine]:
        """Calls fine and returns a list of fines for a member."""
        return self.fineLogic.listFinesMember(memberID)

    def listPaidFines(fine) -> list[Fine]:
        """Calls fine and returns a list of all paid fines."""
        return fine

    def calcFine(self,memberID: str) -> int:
        """Calculates and returns the fine for the member with the given ID."""
        return self.fineLogic.calcFine(memberID)

    def payFines(fine) -> Fine:
        """Placeholder for paying fines. Currently returns fine."""
        return fine

    # Branches
    def listBranches(self) -> list[Branch]:
        """Calls branch and returns a list of branches."""
        return self.branchLogic.listBranches()

    def infoBranch(self, branchID: str) -> Branch:
        """Calls branch and returns information on said branch."""
        return self.branchLogic.infoBranch(branchID)

    def listCopiesInBranch(self, branchID: str) -> list[PhysicalCopy]:
        """Calls upon copy and returns a list of physical copies in a given branch."""
        return self.branchLogic.listCopiesInBranch(branchID)

    def registerBranch(self, branch: Branch) -> Branch:
        """Calls branch and returns a newly registered branch."""
        return self.branchLogic.registerBranch(branch)

    def editBranch(self, branch: Branch) -> Branch:
        """Calls branch and returns a modified branch."""
        return self.branchLogic.editBranch(branch)

    # Categories & Authors
    def registerCategory(self, category: Category) -> Category:
        """Calls category and returns a newly registered category."""
        return self.categoryLogic.registerCategory(category)

    def listCategories(self) -> list[Category]:
        """Returns a list of the categories."""
        return self.categoryLogic.listCategories()

    def editCategory(self, currentCategoryName: str, newCategoryName: str) -> bool:
        """Updates a category name and returns whether it succeeded."""
        return self.categoryLogic.editCategory(currentCategoryName, newCategoryName)

    def registerAuthor(self, author: Author) -> Author:
        """Calls author and returns a new author."""
        return self.datawrapper.registerAuthor(author)

    def listAuthors(self) -> list[Author]:
        """Returns a list of the authors."""
        return self.datawrapper.listAuthors()

    def findAuthorByID(self, authorID: str) -> Author | None:
        """Calls author to find if the author exists by ID."""
        for author in self.listAuthors():
            if author.authorID == authorID:
                return author
        return None

    def editAuthor(self, author: Author) -> bool:
        """Update an author name and return whether it succeeded."""
        return self.datawrapper.editAuthor(author)
