from src.models.member import Member
<<<<<<< HEAD

class MemberUI:
    def __init__(self)-> None:
        pass

    def menuMember(self):
        while True:
            print("Member: n\
            [1] Register New Member n\
            [2] Find and View Member n\
=======
from src.logic.LogicWrapper import LogicWrapper

class MemberUI:
    def __init__(self, logicWrapper: LogicWrapper):
        self.logicWrapper = logicWrapper

    def menuMember(self):
        while True:
            print(
                "Member: n\
                [1] Register New Member n\
                [2] Find and View Member n\
>>>>>>> origin/main
            ")

            choice = input("Please choose an action [1-2]:\t").strip()
            print()

            if choice == "1":
<<<<<<< HEAD
                #RegisterNewMember
=======
                self.registerMember()
>>>>>>> origin/main
                break
                
            elif choice == "2":
                #FindandViewMember
                break
                
            else:
                print("Invalid input, Please try again")        
        

<<<<<<< HEAD
=======

    def registerMember(self):
        newMemberInfo: list[str] = []

        print("Register New Member:")
        newName: str = input("Name of Member:\t").strip()
        newPhoneNumber: str = input("Phone Number:\t").strip()
        newEmailAddress: str = input("Email Address:\t").strip()
        print()
>>>>>>> origin/main

        newMemberInfo.append(newName)
        newMemberInfo.append(newPhoneNumber)
        newMemberInfo.append(newEmailAddress)
        savedMemberInfo = self.logicWrapper.registerMember(newMemberInfo) # sends info to the logic wrapper

        # missing from logiclayer
        print

        
    def listMembers(self): #Addmin
        print("All Members:")

# May need to add more search option such as name
    def infoMember(self):
        print("Find and View Member:")
        idMember = input("Please enter Member ID:\t")
        print()

        print("Member Information:")
        print(f"Member ID: {}")
        print(f"Name: {}")
        print(f"Phone Number: {}")
        print(f"Email Address: {}")

    def editMember(self):
        edit = input("Type \"edit\" to modify member information:\t")
        print()

        print("Modifying member with the ID M-JJO-1:")
        print(f"[1] Name: {}")
        print(f"[2] Phone Number: {}")
        print(f"[3] Email Address: {}")
        select = input("Please select what you would like to modify [1-3]:\t")


