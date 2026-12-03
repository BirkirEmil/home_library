from models.fine import Fine
from data.DataWrapper import DataWrapper

class FineLogic:
    def __init__(self, dataWrapper: DataWrapper)-> None:
        self.dataWrapper = dataWrapper
        

        
    def listCurrentOverdues(self):
        raise

    def listFinesMember(self, memberID:int)-> list[Fine]:
        getMember = self.dataWrapper.infoMember(memberID)

        getMemberLoanHistory = self.dataWrapper.listLoanHistoryMember(memberID)
        return [getMember,getMemberLoanHistory]
        #return self.dataWrapper.listFinesMember(memberID)
    
    def calcFine(self):
        raise

    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise