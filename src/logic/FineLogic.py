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
        getMember = self.dataWrapper.listLoanHistoryMember(memberID)
        return [getMember]
    
    def calcFine(self,memberID):
        '''Calculates the fine for a member'''
        getInfo = self.dataWrapper.listLoanHistoryMember(memberID)

        FINE_RATE = 100

        dateToday = date.today()
        dueDate = dateToday - timedelta(days=30)
        fine = dateToday - dueDate

        if dateToday > dueDate:
            return(f"{memberID} skuldar: {fine.days * FINE_RATE}.kr")
        else:
            return(f"{memberID} skuldar 0kr")

    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise