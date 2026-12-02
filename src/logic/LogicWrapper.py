from src.models.author import Author
from src.models.book import Book
from src.models.branch import Branch
from src.models.category import Category
<<<<<<< HEAD
#from src.models.exception import Exception
=======
from src.models.exceptions import Exceptions
>>>>>>> origin/main
from src.models.fine import Fine
from src.models.loan import Loan
from src.models.member import Member
from src.models.physicalCopy import PhysicalCopy
from src.models.reservation import Reservation

from src.logic.BranchLogic import BranchLogic
<<<<<<< HEAD


from src.data.DataWrapper import DataWrapper

class LogicWrapper:
    """The single entry point to the logic layer.
    
    Gives the UI layer access to the systems logic. 
    Each method hands the work to a specific logic class that handles the operations,
    so the UI does not need to know how it is done.
    """
    def __init__(self) -> None:
        self.BranchLogic = BranchLogic()
        
        
        
        
        
        self.Datawrapper = DataWrapper()

#Members
    def registerMember(member:Member)-> Member:
        '''Calls upon member data and returns newly made member data'''
        member.memberID=1
        return member

    def listMembers(member:list)-> list[Member]:
        '''Calls upon all members and returns a list'''
        return [member] #Á að vera list

    def infoMember(member:Member)-> Member:
        '''Calls upon the given member and returns appropriate info'''
        return member

=======
from src.data.DataWrapper import DataWrapper

class LogicWrapper:
    """The single entry point to the logic layer.
    
    Gives the UI layer access to the systems logic. 
    Each method hands the work to a specific logic class that handles the operations,
    so the UI does not need to know how it is done.
    """
    def __init__(self) -> None:
        self.BranchLogic = BranchLogic()
        self.Datawrapper = DataWrapper()

#Members
    def registerMember(member:Member)-> Member:
        '''Calls upon member data and returns newly made member data'''
        return member

    def listMembers(member:list)-> list[Member]:
        '''Calls upon all members and returns a list'''
        return [member] #Á að vera list

    def infoMember(member:Member)-> Member:
        '''Calls upon the given member and returns appropriate info'''
        return member

>>>>>>> origin/main
    def editMember(member)-> Member:
        '''Calls upon member and returns newly modified member data'''
        return member
    
#Books
    def registerBook(book)-> Book:
        '''Calls upon book and returns newly made book data'''
        return book

    def listBook(book)-> list[Book]:
        '''Calls upon book and returns list of books'''
        return [book]

    def infoBook(book)-> Book:
        '''Calls upon book and returns info about said book'''
        return book

    def editBook(book)-> Book:
        '''Calls upon book and returns newly modified book data'''
        return book

    def registerCopy(copy)-> PhysicalCopy:
        '''Calls upon physicalCopy and returns a newly registered physical copy'''
        return copy

    def listBookCopies(copy)-> list[PhysicalCopy]:
        '''Calls upon copy and returns a list of copy of a book'''
        return [copy]

#Loans
    def registerLoan(loan)-> Loan:
        '''Calls upon loan and registers a new loan'''
        return loan

    def listLoans(loan) -> list[Loan]:
        '''Calls upon loan and returns a list of all current loans'''
        return [loan]

    def listLoanMember(loan)-> list[Loan]:
        '''Calls upon loan and returns a list of all member's current loan'''
        return [loan]

    def listLoanHistoryMember(loan)-> list[Loan]:
        '''Calls upon loan and returns a list of member's loan history'''
        return [loan]

    def infoLoanCopy(loan)-> Loan:
        '''Calls upon loan and returns info loaned copy'''
        return loan

    def listLoanCopyHistory(loan)-> list[Loan]:
        '''Calls upon loan and returns copy's loan history'''
        return loan

    def registerReturnCopy(loan)-> Loan:
        '''Calls upon loan and registers new return for copy'''
        return loan

#Reservations
    def registerReserve(reservation)-> Reservation:
        '''Calls reservation and registers new reservation for book'''
        return reservation

    def listBookReserve(reservation)-> list[Reservation]:
        '''Calls reservation and returns a list of reservations made for a book'''
        return [Reservation]

    def listMemberReserve(reservation)-> list[Reservation]:
        '''Calls reservation and returns a list of reservation for a member'''
        return reservation

    def cancelReserve(reservation)-> Reservation:
        '''Calls reservation and cancels reservation for a member'''
        return reservation

#Fines
    def listCurrentOverdues(fine)-> list[Fine]:
        '''Calls fine and returns a list of all current overdues and fines'''
        return [fine]

    def listFinesMember(fine)-> list[Fine]:
        '''Calls fine and returns a list of fines for a member'''
        return [fine]

    def listPaidFines(fine)-> list[Fine]:
        '''Calls fine and returns a list of all paid fines'''
        return [fine]

    def payFines(fine)-> Fine:
        '''Calls fine and returns a paid fine'''
        return fine

#Branches
    def registerBranch(self, newBranchInfo)-> Branch:
        '''Calls branch and returns a newly registered branch'''
        
        return self.BranchLogic.registerBranch(self.Datawrapper, newBranchInfo)
       
<<<<<<< HEAD

        


=======
>>>>>>> origin/main
    def listBranches(branch)-> list[Branch]:
        '''Calls branch and returns a list of branches'''
        return branch

    def infoBranch(branch)-> Branch:
        '''Calls branch and returns information on said branch'''
        return branch

    def editBranch(branch)-> Branch:
        '''Calls branch and returns a modified branch'''
        return branch
    
    def listCopiesInBranch(branch)-> list[Branch]:
        '''Calls upon copy and returns a list of physicalCopies in a given branch'''
        return [branch]

#Categories & Authors
    def registerCategory(category)-> Category:
        '''Calls category and returns a newly registered category'''
        return category

    def editCategory(category)-> Category:
        '''Calls category and returns a modified category'''
        return category

    def registerAuthor(author)-> Author:
        '''Calls author and returns a newly registered author'''
        return author

    def editAuthor(author)-> Author:
        '''Calls author and returns a modified author'''
<<<<<<< HEAD
        return author
=======
        return author

    def expentions(exceptions)-> Exceptions:
        return exceptions
>>>>>>> origin/main
