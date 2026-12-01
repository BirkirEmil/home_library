from models import author
from models import book
from models import branch
from models import category
from models import exception
from models import fine
from models import loan
from models import member
from models import physicalCopy

class logicWrapper:
    def __init__(self):
        pass
    
    def regMember(member:list)-> member:
        '''Calls upon member data and returns newly made member data'''
        return member

    def listMembers(member:list)-> member[member]:
        '''Calls upon all members and returns a list'''
        return [member] #Á að vera list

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