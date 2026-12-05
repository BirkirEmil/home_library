from models.fine import Fine
import json


class FineData:
    def __init__(self)->None:
        pass

    def readFile(self):
        memberDataFile = "jsonData/members.json"
        with open(memberDataFile, "r", newline="", encoding="utf-8")as memberFile:
            memberData = json.load(memberFile)
        return memberData

    def loadCurrentOverdues(self):
        pass

    def loadFinesMember(self,memberID):
        memberInfo = self.readFile()
        for info in memberInfo:
            print(memberID)
            if info["ID"] == memberID:
                print("Já", memberID)
                returnData = [
                    info["ID"],
                    info["Name"],
                    info["Loans"]
                ]
            else:
                print("Neipp")
                
            return returnData

        return memberID

    def updateFine(self):
        pass

    def saveFine(self):
        pass

    def loadPaidFines(self):
        pass