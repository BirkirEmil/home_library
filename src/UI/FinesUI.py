<<<<<<< HEAD
from src.models.fine import Fine
from src.logic.LogicWrapper import LogicWrapper
=======
from models.fine import Fine
from logic.LogicWrapper import LogicWrapper
>>>>>>> origin/main

class FinesUI:
    def __init__(self, logicWrapper: LogicWrapper, fine: Fine)-> None:
        self.logicWrapper = logicWrapper
        self.fine = fine

    def menuFiles(self):
        while True:
            print("Fines: n\
            [1] Member Fines n\
            [2] Record Fine n\
            ")

            choice = input("Please choose an action [1-2]:\t").strip()
            print()
            
            if choice == "1":
                self.memberFines()
                break
            elif choice == "2":
                self.recordFine()
                break
            else:
                print("Invalid input, Please try again")

<<<<<<< HEAD
    #def memberFines():
=======
    def memberFines(self):
        leListi123 = []
        memberID = input("Please enter member's ID: ").strip()

        getLoanMember = self.logicWrapper.listLoanMember(self)
        print(getLoanMember)


>>>>>>> origin/main
