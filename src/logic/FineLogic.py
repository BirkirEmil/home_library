from models.fine import Fine
from data.DataWrapper import DataWrapper

class FineLogic:
    def __init__(self)-> None:
        #self.logicWrapper = LogicWrapper
        #self.dataWrapper = DataWrapper
        #self.fine = fine
        pass
    def listCurrentOverdues(self):
        raise

    def listFinesMember(self, memberID:int)-> Fine:
        #print(memberID)
        return memberID + 3
    
    def calcFine(self):
        raise

    def regFine(self):
        raise

    def listPaidFines(self):
        raise

    def payFines(self):
        raise