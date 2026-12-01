from models import author
from models import book
from models import branch
from models import category
from models import exception
from models import fine
from models import loan
from models import member
from models import physicalCopy

def regMember(member:list)-> member:
    '''Calls upon member data and returns newly made member data'''
    return member

def listMembers(member:list)-> member[member]:
    '''Calls upon all members and returns a list'''
    return [member] #Á að vera list. Þarf að laga

def infoMember(member)-> member:
    '''Calls upon the given member and returns appropriate info'''
    return member

def editMember(member)-> member:
    '''Calls upon member and returns newly modified member data'''
    return member

def regBook(book)-> book:
    '''Calls upon book and returns newly made book data'''
    return book

def listBook()-> book[book]:
    '''Calls upon book and returns list of books'''
    return [book]

def infoBook(book)-> book:
    '''Calls up book and returns information about said book'''
    return book

def editBook(book)-> book:
    '''Calls upon book and edits info on said book'''
    return book

def regCopy(physicalCopy)-> physicalCopy:
    '''Registers a new physical copy'''
    return physicalCopy

def listBookCopies(book)-> list[listBookCopies]:
    '''Returns a list of copies of a given book'''
    return [book]

def listCopiesInBranch(physicalCopy)-> list[listCopiesInBranch]:
    '''Returns list of physical copies in a given branch'''
    return [physicalCopy]