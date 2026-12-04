from models.loan import Loan
from logic.LogicWrapper import LogicWrapper

class LoanUI:
    def __init__(self, logicWrapper: LogicWrapper, fancyTerminal: FancyTerminal) -> None:
        self.logicWrapper = logicWrapper
        self.fancyTerminal = fancyTerminal

    def menuLoan(self):
        while True:
            self.fancyTerminal.topBanner()
            # difrent for ADDMIN
            print(
                "Loans: \n"
                "[1] Register Loan\n"
                "[2] Member with Loans\n"
                "[3] Information of Loaned Copy\n"
                "[4] Return Loan"
            )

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
        print("Register New Loan:")
        memberID = input("Enter Member ID:\t").strip()
        copyID = input("Enter Copy ID:\t").strip()
        print()

        savedLoanInfo = self.logicWrapper.registerLoan(memberID, copyID)
        # Not sure if using listBookCopies is right?
        book = self.logicWrapper.listBookCopies(copyID)

        if savedLoanInfo is not None:
            print(f"Member with ID of {savedLoanInfo.memberID} is loaning copy of {book.copyTitle}?")
            confermation = input("Please enter (Y/N):\t")
            print()

            if confermation.lower() == "y":
                if savedLoanInfo is not None:
                    print("Loan successfully added!")
                    print()

                    print(savedLoanInfo)
                    # Need to add date
                    print(
                        f"Loan Date: {}\n"
                        f"Due Date: {}"
                    )
            elif confermation.lower() == "n":
                return # IDK if corect
            else:
                print("PLease chose ether Y for Yes and N for No")
        else:
        # posible errors
        # member already has max loned
        # member id does not exist
        # copy in alrady loned out
        # copy id does not exists

#-----------------------------------------------------------------------------------------------------

    def listLoans(self): #ADDMIN
        print("View all Current Loans:")
        loans = self.logicWrapper.listLoans()
        book = self.logicWrapper.infoBook()

        if loans is not None:
        # May want to do the print below bold if time alowes
            print("COPY ID\t\tBOOK TITLE\t\tAUTHOR/S\t|\tDATE LOANED\t|\tMEMBER ID\t\tMEMBER NAME\t|\tSTATUS")
            for loan in loans:
                # Missing info in print
                print(f"{loan.copyLoaned}\t\t{}\t\t{}\t|\t{loan.loanDate}\t|\t{loan.memberLoaned}\t\t{}\t|\t{}")



    def listLoanMember(self):
        print("Member with Loan:")
        # May need to add more search option such as name
        memberID = int(input("Please enter Member ID:\t")).strip()
        print() 

        loanMember = self.logicWrapper.listLoanMember(memberID)

        # Need to check if meber id exists

        print(f"Member with the ID of {loanMember.memberID} has loaned out:")
        print("COPY ID\t\tBOOK TITLE\t\tAUTHOR/S\t|\tDATE LOANED\t|\tSTATUS")
        for loanedMembers in loanMember:
            # Missing info in print
            print(f"{}\t\t{}\t\t{}\t|\t{}\t|\t{}")
        # Need to add history 
        #listLoanHistoryMember(self):



    def infoLoanCopy(self):
        print("Information of Loaned Copy:")
        # May need to add more search option such as name
        copyID = int(input("Please enter Copy ID:\t")).strip()
        print() 

        loanCopy = self.logicWrapper.infoLoanCopy(copyID)

        # Need to check if copy id exists

        print(f"Info for the Copy with the ID of {loanCopy.copyID}:")
        # Most likly wrong info
        print(
            f"Copy ID: {loanCopy.copyID}\n"
            f"Title: {loanCopy.copyTitle}\n"
            f"Branch: {loanCopy.copyBranch}"
        )
        print()

        print("Current Status and History:")
        print("MEMBER ID\t\tNAME\t|\tDATE LOANED\t|\tSTATUS")
        for loanedCopys in loanCopy:
            # Missing info in print
            print(f"{}\t\t{}\t|\t{}\t|\t{}")
        # Need to add history 
        #listLoanCopyHistory(self):



    def registerReturnCopy(self):
        print("Register Return:")
        copyID = int(input("Please enter Copy ID:\t")).strip()
        print()

        # Missing

        print(
            f"Title: {}"
            f"Borrower: {}"
        )

        # missing / if action sucsesful
        print("Returned successfully!")



    def listCurrentOverdues(self): #ADDMIN
        print("All Overdue Loans:")
        # Missing

        # What if there is no Loans?

        # May want to do the print below bold if time alowes
        print("COPY ID\t\tBOOK TITLE\t|\tMEMBER ID\t|\tMEMBER NAME\t|\tDUE DATE\t|\tDAYS OVERDUE")
        for ... in ...:
            # Missing info in print
            print(f"{}\t\t{}\t|\t{}\t\t{}\t|\t{}\t|\t{}")

