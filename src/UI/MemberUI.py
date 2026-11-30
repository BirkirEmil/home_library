class MemberUI:
    print("Member:\n[1] Register new member\n[2] Find a member")
    input("Please select an action [1-2]:\t")
    def __init__(self, memberID : str, memberName : str, memberPhone : str, memberEmail : str):
        self.memberID = memberID
        self.memberName = memberName
        self.memberPhone = memberPhone
        self.memberEmail = memberEmail

    def menuMember(self):
        print("Member:")
        print("[1] Register New Member")
        print("[2] Find and View Member")
        select = input("Please select an action [1-2]:\t")

    def regMember(self):
        print("Register New Member:")
        nameMember = input("Name of Member:\t")
        phoneNumberMember = input("Phone Number:\t")
        emailAddressMember = input("Email Address:\t")
        
    def listMembers(): #Addmin

    def infoMember():

    def editMember():