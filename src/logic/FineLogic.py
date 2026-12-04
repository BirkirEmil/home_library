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
        FINE_RATE = 100
        getInfo = self.dataWrapper.listLoanHistoryMember(memberID)

        loanDate = getInfo.loanDate
        loanDueDate = getInfo.loanDueDate
        returnDate = getInfo.returnDate
        fine = returnDate - loanDueDate
        print(fine)

        if fine > 0:
            return "Þú skuldar:",fine * FINE_RATE,".kr"
        else:
            return "Þú skuldar 0"

        return getInfo

    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise