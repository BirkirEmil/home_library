from models.loan import Loan
from data.DataWrapper import DataWrapper
from datetime import date, datetime, timedelta

class LoanLogic:
    def __init__(self, dataWrapper: DataWrapper):
        self.dataWrapper = dataWrapper

    def registerLoan(self, memberID, copyID):

        loanDate = date.today()
        loanDueDate = loanDate + timedelta(days=30)

        loan = Loan(
            memberID = memberID,
            copyID = copyID,
            loanDate = loanDate,
            loanDueDate = loanDueDate,
            status = "Active"
        )

        result = self.dataWrapper.registerLoan(memberID, copyID)

        if result is True:
            return loan
        return result


    def listLoans(self):
        return self.dataWrapper.listLoans()


    def listLoanMember(self, memberID):
        return self.dataWrapper.listLoanMember(memberID)


    def infoLoanCopy(self, copyID):
        return self.dataWrapper.infoLoanCopy(copyID)


    def registerReturnCopy(self, copyID):
        data = self.dataWrapper.registerReturnCopy(copyID)

        if data == True:
            return "Copy return success!"
        else:
            return "Copy not loaned!"


    def listCurrentOverdues(self):
        data = self.dataWrapper.listCurrentOverdues()
        print(data)

        today = date.today().strftime("%d-%m-%y")
        for i in data:
            print(i)

        return data

    def editFineStatus(self):
        getLoanInfo = self.dataWrapper.listLoans()
        dateToday = date.today()

        for info in getLoanInfo:
            fineStatus = info["fineStatus"]
            loanDueDate = datetime.strptime(info["dueDate"], "%d-%m-%y").date()
            if dateToday >= loanDueDate:
                loanDueDate = loanDueDate.strftime("%d-%m-%y")
                fineStatus = "Active"
                copyID = info["CopyID"]
        self.dataWrapper.saveFineStatus(fineStatus,copyID)
            