from models.loan import Loan

class LoanData:

    def __init__(self):
        pass

    def getBookData(self):
        return self.readFile("../dataFiles/members.json")

    def loadLoans(self) -> list[Loan]:
        listMember = []
        memberList = self.readFile()
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = loanInfo["CopyID"],
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["dueDate"],
                    status = loanInfo["fineStatus"]
                )
                listMember.append(loanInfo)
        return listMember

    def loadLoanCopy(self, copyID):
        listMember = []
        memberList = self.readFile()
        for member in memberList:
            for loanInfo in member["Loans"]:
                loanInfo: Loan = Loan(
                    memberID = member["ID"],
                    copyID = copyID,
                    loanDate = loanInfo["loanDate"],
                    loanDueDate = loanInfo["dueDate"],
                    status = loanInfo["fineStatus"]
                )
                listMember.append(loanInfo)
        return listMember