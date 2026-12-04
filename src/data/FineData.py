#from models.fine import Fine
import json


class FineData:
    def __init__(self)->None:
        pass

    def readFile(self):
        with open("jsonData/memberData.json", "r", newline="", encoding="utf-8")as memberFile:
            memberData = json.dump(memberFile)
            return memberData

    def loadCurrentOverdues(self):
        pass

    def loadFinesMember(self,memberID):
        memberInfo = self.readFile()
        for member in memberInfo:
            if memberID == member["id"]:
                return([memberID, member["name"],member])

        return memberID

    def updateFine(self):
        pass

    def saveFine(self):
        pass

    def loadPaidFines(self):
        pass