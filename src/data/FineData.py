from models.fine import Fine
from data.DataWrapper import DataWrapper

class FineData:
    def __init__(self, dataWrapper: DataWrapper, fine: Fine)->None:
        self.dataWrapper = dataWrapper
        self.fine = Fine
    def loadCurrentOverdues(self):
        pass

    def loadFinesMember(self):
        raise self

    def updateFine(self):
        pass

    def saveFine(self):
        pass

    def loadPaidFines(self):
        pass