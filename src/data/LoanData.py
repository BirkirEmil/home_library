import json
from datetime import datetime,timedelta
from models.loan import Loan
from data.Helper import Helpers

class LoanData:

    cache:list = None

    def __init__(self):
        self.helpers = Helpers()
        self.fileName = "members.json"

    def getLoanData(self):
        return self.helpers._readFile("members.json")

    def getBookData(self):
        return self.helpers._readFile("bookData.json")

    def saveLoan(self,data):
        self.helpers._writeFile(self.fileName,data)

    def loadCurrentOverdues(self):
        return self.readFile()

    def editFineStatus(self):
        readFile = self.readFile()

        emptyList = []
        for info in readFile:
            print(info)
            for fineStatus in info["Loans"]:
                print(fineStatus)
                if fineStatus["fineStatus"] == "Inactive":
                    emptyList.append({fineStatus["fineStatus"]})
        return emptyList

    def saveFineStatus(self, fineStatus,copyID):
        readFile = self.readFile()

        for info in readFile:
            for loanInfo in info["Loans"]:
                if copyID == loanInfo["CopyID"]:
                    loanInfo["fineStatus"] = fineStatus
        self.saveFile(readFile)

        
