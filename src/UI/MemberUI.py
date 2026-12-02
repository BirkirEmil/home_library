from src.models.member import Member

class MemberUI:
    def __init__(self)-> None:
        pass

    def menuMember(self):
        while True:
            print("Member: n\
            [1] Register New Member n\
            [2] Find and View Member n\
            ")

            choice = input("Please choose an action [1-2]:\t").strip()
            print()

            if choice == "1":
                #RegisterNewMember
                break
                
            elif choice == "2":
                #FindandViewMember
                break
                
            else:
                print("Invalid input, Please try again")        
        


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


