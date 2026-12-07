import json
from datetime import date, timedelta
from models.fine import Fine



class FineData:
    def __init__(self)->None:
        pass

    def readFile(self):
        memberDataFile = "jsonData/members.json"
        with open(memberDataFile, "r", newline="", encoding="utf-8")as memberFile:
            memberData = json.load(memberFile)
        return memberData

    def saveFile(self,data):
        memberData = "jsonData/members.json"
        with open(memberData, "w", newline="", encoding="utf-8")as f:
            json.dump(data)

    def loadCurrentOverdues(self):
        pass

    def loadFinesMember(self,memberID):
        memberInfo = self.readFile()
        
        for info in memberInfo:
            if memberID == info["ID"]:
                id = info["ID"]
                name = info["Name"]
                loans = info["Loans"]["loanInfo"]
                returnData = [
                    id,
                    name,
                    loans,
                ]
                return returnData

    def updateFine(self):
        pass

    def saveFine(self):
        pass

    def loadPaidFines(self):
        pass