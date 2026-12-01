from src.models.author import Author
from src.models.book import Book
from src.models.branch import Branch
from src.models.category import Category
#from src.models.exception import Exception
from src.models.fine import Fine
from src.models.loan import Loan
from src.models.member import Member
from src.models.physicalCopy import PhysicalCopy
from src.models.reservation import Reservation

class DataWrapper:
    def __init__(self):
        pass

#Members
    def regMember(self)-> Member:
        '''Calls upon member and returns a newly registered member'''
        return self

    def listMembers(self)-> list[Member]:
        '''Calls upon member and returns a list of registered members'''
        return self

    def infoMember(self)-> Member:
        '''Calls upon member and returns info about said member'''
        return

    def editMember(self)-> Member:
        '''Calls upon member and returns edited info on member'''
        return self

#Books
    def regBook(self)-> Book:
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
    def regCopy(self)-> PhysicalCopy:
        '''Calls upon PhysicalCopy and returns a newly registered copy'''
        return copyright

    def infoCopy(self)-> PhysicalCopy:
        '''Calls upon PhysicalCopy and returns info about said copy'''
        return self

    def listBookCopies(self)-> list[PhysicalCopy]:
        '''Calls upon PhysicalCopy and returns a list of all copies of a book'''
        return self

#Loans