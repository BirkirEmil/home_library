from src.models.author import Author
from src.models.book import Book
from src.models.branch import Branch
from src.models.category import Category
<<<<<<< HEAD
# from src.models.exception import Exception ## import LibraryError??
=======
from src.models.exceptions import Exceptions
>>>>>>> origin/main
from src.models.fine import Fine
from src.models.loan import Loan
from src.models.member import Member
from src.models.physicalCopy import PhysicalCopy
from src.models.reservation import Reservation

<<<<<<< HEAD
from src.data.BranchData import BranchData

class DataWrapper:
    """The single entry point to the data layer.
    
    Gives the logic layer access to the systems data. 
    Each method hands the work to a specific data class that handles the operations,
    so the logic does not need to do it or know how it is done.
    """
    def __init__(self) -> None:
        self.BranchData = BranchData()
=======
class DataWrapper:
    def __init__(self):
        pass
>>>>>>> origin/main

#Members
    def registerMember(self)-> Member:
        '''Calls upon member and returns a newly registered member'''
        return self

    def listMembers(self)-> list[Member]:
        '''Calls upon member and returns a list of registered members'''
        return self

    def infoMember(self)-> Member:
        '''Calls upon member and returns info about said member'''
        return self

    def editMember(self)-> Member:
        '''Calls upon member and returns edited info on member'''
        return self

#Books
    def registerBook(self)-> Book:
        '''Calls upon book and returns a newly registered book'''
        return self

    def listBooks(self)-> list[Book]:
        '''Calls upon book and returns a list of all books'''
        return self

    def infoBook(self)-> Book:
        '''Calls upon book and returns info about said book'''
        return self

    def editBook(self)-> Book:
        '''Calls upon book and returns modified book'''
        return self

#Copies
    def registerCopy(self)-> PhysicalCopy:
        '''Calls upon PhysicalCopy and returns a newly registered copy'''
        return copyright

    def infoCopy(self)-> PhysicalCopy:
        '''Calls upon PhysicalCopy and returns info about said copy'''
        return self

    def listBookCopies(self)-> list[PhysicalCopy]:
        '''Calls upon PhysicalCopy and returns a list of all copies of a book'''
        return self

#Loans
    def registerLoan(self)-> Loan:
        '''Calls upon loan and returns a newly registered loan'''
        return self

    def listLoans(self)-> list[Loan]:
        '''Calls upon loan and returns a list of loans'''
        return [self]

    def listLoanMember(self)-> list[Loan]:
        '''Calls upon loan and returns a list of loans for a member'''
        return self
    
    def listLoanHistoryMember(self) -> list[Loan]:
        '''Calls upon loan and returns a list of member's loan history'''
        return self

    def infoLoanCopy(self)-> Loan:
        '''Calls upon loan and returns info on loaned copy'''
        return self

    def listLoanCopyHistory(self)-> list[Loan]:
        '''Calls upon loan and returns a list of copy's loan history'''
        return self

    def registerReturnCopy(self)-> Loan:
        '''Calls upon loan and returns a newly registered return'''
        return self

#Reservations
    def registerReserve(self)-> Reservation:
        '''Calls upon reservation and returns a newly registered reservation'''
        return self

    def listBookReserve(self)-> list[Reservation]:
        '''Calls upon reservation and returns a list of reservations for a book'''
        return self

    def listMemberReserve(self)-> list[Reservation]:
        '''Calls upon reservation and returns a list of reservations attatched to a member'''
        return self

    def cancelReserve(self)-> Reservation:
        '''Calls upon reservation and cancels out a reservation'''
        return self

#Fines
    def listCurrentOverdues(self)-> list[Fine]:
        '''Calls upon fines and lists all overdue loans'''
        return self

    def listFinesMember(self)-> list[Fine]:
        '''Calls upon fines and lists all fines attatched to a member'''
        return self

    def calcFine(self)-> Fine:
        '''Calls upon fines and calculates fines from day of overdue'''
        return self

    def registerFine(self)-> Fine:
        '''Calls upon fines and registers a fine in the system'''
        return self

    def listPaidFines(self)-> list[Fine]:
        '''Calls upon fines and lists all paid fines'''
        return self

    def payFines(self)-> Fine:
        '''Calls upon fines and registers a paid fine into the data layer'''
        return self

#Branches
<<<<<<< HEAD
    def registerBranch(self, newBranchInfo)-> Branch:
        '''Calls upon branch and registers a new branch'''
        
        return self.BranchData.saveBranch(newBranchInfo)
        
        
=======
    def registerBranch(self)-> Branch:
        '''Calls upon branch and registers a new branch'''
        return self
>>>>>>> origin/main

    def listBranches(self)-> list[Branch]:
        '''Calls upon branch and lists all branches'''
        return self

    def infoBranches(self)-> Branch:
        '''Calls upon branch and returns info on said branches'''
        return self

    def editBranches(self)-> Branch:
        '''Calls upon branch and returns modified info on branch'''
        return self

    def listCopiesInBranch(self)-> list[Branch]:
        '''Calls upon branch and lists all copies of a book in a given branch'''
        return self

#Author & Category
    def registerAuthor(self)-> Author:
        '''Calls upon author and returns a newly registered author'''
        return self

    def editAuthor(self)-> Author:
        '''Calls upon author and returns modified info on author'''
        return self

    def registerCategory(self)-> Category:
        '''Calls upon category and returns a newly registered category'''
        return self

    def editCategory(self)-> Category:
        '''Calls upon category and returns modified info on category'''
<<<<<<< HEAD
        return self
    
=======
        return self
>>>>>>> origin/main
