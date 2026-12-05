from models.loan import Loan
from logic.LogicWrapper import LogicWrapper
from UI.Terminal import FancyTerminal

class LoanUI:
    def __init__(self, logicWrapper: LogicWrapper, fancyTerminal: FancyTerminal) -> None:
        self.logicWrapper = logicWrapper
        self.fancyTerminal = fancyTerminal

#-----------------------------------------------------------------------------------------------------

    def validID(self, inputs: str) -> int | None:
        try:
            inputID = int(input(inputs).strip())

            if inputID > 0:
                return inputID
            else:
                print("IDs are greater then 0")
        except ValueError:
            print("Please enter a valid ID (must be a number)")

#-----------------------------------------------------------------------------------------------------

    def menuLoan(self):
        while True:
            #self.fancyTerminal.topBanner()
            # difrent for ADDMIN
            print("Loans: \n"
                  "[1] Register Loan\n"
                  "[2] Member with Loans\n"
                  "[3] Information of Loaned Copy\n"
                  "[4] Return Loan")
            choice = input("Please choose an action [1-4]:\t").strip()
            print()

            if choice == "1":
                self.registerLoan()
                break
            elif choice == "2":
                self.listLoanMember()
                break
            elif choice == "3":
                self.infoLoanCopy()
                break
            elif choice == "4":
                self.registerReturnCopy()
                break
            else:
                print("Invalid input, Please try again")        

#-----------------------------------------------------------------------------------------------------
        
    def registerLoan(self):
        #self.fancyTerminal.topBanner()

        print("Register New Loan:")
        memberID = self.validID("Enter Member ID:\t")
        copyID = self.validID("Enter Copy ID:\t")
        print()

        if not self.logicWrapper.existsMemberIDLoan(memberID):
            print("This member ID does not exist!")
        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")

        copyT = self.logicWrapper.infoCopy(copyID)

        print(f"Member with ID of {memberID} is loaning copy of {copyT.copyTitle}?")
        confermation = input("Please enter (Y/N):\t")

        if confermation.lower() == "y":
            loan = Loan(memberID = memberID, copyID = copyID)
            newLoan = self.logicWrapper.registerLoan(loan)

            print("Loan successfully added!")
            print()

            print(f"|Loan Date: {newLoan.loanDate}\n",
                  f"|Due Date: {newLoan.loanDueDate}")
                  # Should i add status?
        elif confermation.lower() == "n":
            print("Loan registration cancelled!")
        else:
            print("PLease chose ether Y for Yes and N for No")

        # posible errors
        # member already has max loned
        # copy in alrady loned out

#-----------------------------------------------------------------------------------------------------

    def listLoans(self): #ADDMIN
        #self.fancyTerminal.topBanner()
        print("View all Current Loans:")
        loanList: list[Loan] = self.logicWrapper.listLoans()

        if loanList is not None:
        # May want to do the print below bold if time alowes
            print("COPY ID\t\tBOOK TITLE\t\tAUTHOR/S\t|\tDATE LOANED\t|\tMEMBER ID\t\tMEMBER NAME\t|\tSTATUS")
            for loan in loanList:
                copy = self.logicWrapper.infoCopy(loan.copyID)
                book = self.logicWrapper.infoBook(copy.bookID)
                member = self.logicWrapper.infoMember(loan.memberID)
                print(f"{loan.copyID}\t\t{book.bookName}\t\t{book.bookAuthor}\t|\t{loan.loanDate}\t|\t{loan.memberID}\t\t{member.memberName}\t|\t{loan.status}")
        else:
            print("There are no loans registered!")

#-----------------------------------------------------------------------------------------------------

    def listLoanMember(self):
        #self.fancyTerminal.topBanner()
        print("Member with Loan:")
        # May need to add more search option such as name
        memberID = self.validID("Please enter Member ID:\t")
        print() 

        if not self.logicWrapper.existsMemberIDLoan(memberID):
            print("This member ID does not exist!")

        loanMember: list[Loan] = self.logicWrapper.listLoanMember(memberID)

        if loanMember is not None:
            self.fancyTerminal.topBanner()
            print(f"Member with the ID of {loanMember.memberID} has loaned out:")
            print("COPY ID\t\tBOOK TITLE\t\tAUTHOR/S\t|\tDATE LOANED\t|\tSTATUS")
            for loanedMembers in loanMember:
                copy = self.logicWrapper.infoCopy(loanedMembers.copyID)
                book = self.logicWrapper.infoBook(copy.bookID)
                print(f"{loanedMembers.copyID}\t\t{book.bookName}\t\t{book.bookAuthor}\t|\t{loanedMembers.loanDate}\t|\t{loanedMembers.status}")
        else:
            print("This member has no loans curently")

#-----------------------------------------------------------------------------------------------------

    def infoLoanCopy(self):
        #self.fancyTerminal.topBanner()
        print("Information of Loaned Copy:")
        # May need to add more search option such as name
        copyID = self.validID("Please enter Copy ID:\t")
        print() 

        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")

        loanCopy: Loan = self.logicWrapper.infoLoanCopy(copyID)

        if loanCopy is not None:
            print(f"Info for the Copy with the ID of {loanCopy.copyID}:")
            copy = self.logicWrapper.infoCopy(loanCopy.copyID)
            branch = self.logicWrapper.infoBranch(copy.copyLoc)
            print(f"Copy ID: {loanCopy.copyID}\n"
                  f"Title: {copy.copyTitle}\n"
                  f"Branch: {branch.branchName}")
            print()

            print("Current Status and History:")
            print("MEMBER ID\t\tNAME\t|\tDATE LOANED\t|\tSTATUS")
            for loanedCopys in loanCopy:
                member = self.logicWrapper.infoMember(loanedCopys.memberID)
                print(f"{loanedCopys.memberID}\t\t{member.memberName}\t|\t{loanedCopys.loanDate}\t|\t{loanedCopys.status}")
        else:
            print("This copy has not been loned")

#-----------------------------------------------------------------------------------------------------

    def registerReturnCopy(self):
        #self.fancyTerminal.topBanner()
        print("Register Return:")
        copyID = self.validID("Please enter Copy ID:\t")
        print()

        if not self.logicWrapper.existsCopyIDLoan(copyID):
            print("This copy ID does not exist!")

        loanCopy: Loan = self.logicWrapper.infoLoanCopy(copyID)

        copy = self.logicWrapper.infoCopy(loanCopy.copyID)
        book = self.logicWrapper.infoBook(copy.bookID)
        member = self.logicWrapper.infoMember(loanCopy.memberID)

        if loanCopy is not None:
            print(
                f"Title: {book.bookName}"
                f"Borrower: {member.memberName}"
            )
            print()
            
            print("Returned successfully!")

        # WHat if th book is not loned out
        # might add (y/n)

#-----------------------------------------------------------------------------------------------------

    def listCurrentOverdues(self): #ADDMIN
        #self.fancyTerminal.topBanner()
        print("All Overdue Loans:")
        # Missing

        # What if there is no Loans?

        # May want to do the print below bold if time alowes
        print("COPY ID\t\tBOOK TITLE\t|\tMEMBER ID\t|\tMEMBER NAME\t|\tDUE DATE\t|\tDAYS OVERDUE")
        #for ... in ...:
            # Missing info in print
            #print(f"{}\t\t{}\t|\t{}\t\t{}\t|\t{}\t|\t{}")

