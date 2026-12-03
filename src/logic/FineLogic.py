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
        for i in getMember:
            print(i)

        return [getMember]
    
    def calcFine(self,memberID):
        '''Calculates the fine for a member'''
        getLoanInfo = self.dataWrapper.listLoanHistoryMember(memberID)
        for i in getLoanInfo:
            print(i)
        print(getLoanInfo)

    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise