from models import member

class MemberUI:
    def __init__(self, memberID: str, memberName: str, memberPhone: str, memberEmail: str)-> None:
        self.memberID = memberID
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail
    print("Member:\n[1] Register new member\n[2] Find a member")
    input("Please select an action [1-2]:\t")


    def menuMember(self):
        print("Member:")
        print("[1] Register New Member")
        print("[2] Find and View Member")
        select = input("Please select an action [1-2]:\t")
        print()

    def regMember(self):
        print("Register New Member:")
        nameMember = input("Name of Member:\t")
        phoneNumberMember = input("Phone Number:\t")
        emailAddressMember = input("Email Address:\t")
        print()
        
    def listMembers(self): #Addmin
        print("All Members:")

# May need to add more search option such as name
    def infoMember(self):
        print("Find and View Member:")
        idMember = input("Please enter Member ID:\t")
        print()

        print("Member Information:")
        print(f"Member ID: {self.memberID}")
        print(f"Name: {self.memberName}")
        print(f"Phone Number: {self.memberPhone}")
        print(f"Email Address: {self.memberEmail}")

    def editMember(memberName: str, memberPhone: str, memberEmail: str):
        edit = input("Type \"edit\" to modify member information:\t")
        print()

        print("Modifying member with the ID M-JJO-1:")
        print(f"[1] Name: {memberName}")
        print(f"[2] Phone Number: {memberPhone}")
        print(f"[3] Email Address: {memberEmail}")
        select = input("Please select what you would like to modify [1-3]:\t")


