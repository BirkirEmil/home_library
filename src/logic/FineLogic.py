from datetime import date, timedelta

from models.fine import Fine
from data.DataWrapper import DataWrapper

class FineLogic:
    def __init__(self, dataWrapper: DataWrapper)-> None:
        self.dataWrapper = dataWrapper
              
    def listCurrentOverdues(self):
        raise

    def listFinesMember(self, memberID:int)-> list[Fine]:
        '''Calls fine and returns a list of fines for a member'''
        getMember = self.dataWrapper.listFinesMember(memberID)
        if getMember == []:
            return("Member has no outstanding loans")
        else:
            return getMember
    
    def calcFine(self,memberID):
        '''Calculates the fine for a member'''
        getInfo = self.dataWrapper.listFinesMember(memberID)

        FINE_RATE = 100




    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise