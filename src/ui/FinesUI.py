from models.fine import Fine
from models.loan import Loan
from logic.LogicWrapper import LogicWrapper

class FinesUI:
    def __init__(self, logicWrapper: LogicWrapper)-> None:
        self.logicWrapper = logicWrapper
        
    def menuFines(self):
        while True:
            print("Fines: \n"
            "[1] Member Fines \n"
            "[2] Record Fine \n"
            )

            choice = input("Please choose an action [1-2]: ").strip()
            print()
            
            if choice == "1":
                self.memberFines()
                break
            elif choice == "2":
                self.recordFine()
                break
            else:
                print("Invalid input, Please try again")

    def memberFines(self):
        ''''Á að skila lista af fines fyrir ákveðin member'''
        memberID = int(input("Please enter member's ID: "))
        getLoanInfo = self.logicWrapper.listFinesMember(memberID)

        for memberFine in getLoanInfo:
            print(f"{memberFine.id} {memberFine.name} {memberFine.loans}")
        #print(f"{getLoanInfo[0]} {getLoanInfo[1]} {getLoanInfo[2]}")

    #def recordFine(self):
    #    memberID = int(input("Please enter member's ID: "))
    #
    #    getLoanMember = self.logicWrapper.listFinesMember(memberID)
    #    print(getLoanMember)