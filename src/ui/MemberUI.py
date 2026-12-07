from models.member import Member
from logic.LogicWrapper import LogicWrapper
from UI.Terminal import FancyTerminal

class MemberUI:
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

    def menuMember(self):
        while True:
            #self.fancyTerminal.topBanner()

            print("Member:\n"
                  "[1] Register New Member\n"
                  "[2] Find and View Member")
            choice = input("Please choose an action [1-2]:\t").strip()
            print()

            if choice == "1":
                self.registerMember()
                break
            elif choice == "2":
                self.findAndViewMember()
                break   
            else:
                print("Invalid input, Please try again")        

#-----------------------------------------------------------------------------------------------------

    def registerMember(self):
        #self.fancyTerminal.topBanner()

        print("Register New Member:")
        
        member = Member(memberName = input("Name of Member:\t").strip(),
                        memberPhone = input("Phone Number:\t").strip(),
                        memberEmail = input("Email Address:\t").strip())
        print()

        member = self.logicWrapper.registerMember(member)

        # not sure if works? / the logicwraper sould do this?
        if member == "phone":
            print("ERROR: Phone Number enterd already exists!")
        elif member == "email":
            print("ERROR: Email enterd already exists!")
        elif member is not None:
            print("Member successfully added!")
            print()

            print(f"ID: {member.memberID}\n"
                  f"Name: {member.memberName}\n"
                  f"Phone Number: {member.memberPhone}\n"
                  f"Email Address: {member.memberEmail}")
        else:
            print("ERROR: Member already exists!")

#-----------------------------------------------------------------------------------------------------
        
    def listMembers(self): #Addmin
        #self.fancyTerminal.topBanner()

        print("All Members:")
        members = self.logicWrapper.listMembers()

        if members is not None:
            # May want to do the print below bold if time alowes
            print("MEMBER ID\t|\tFULL NAME\t|\tPHONE NUMBER\t|\tEMAIL ADDRESS")
            for member in members:
                print(f"{member.memberID}\t|\t{member.memberName}\t|\t{member.memberPhone}\t|\t{member.memberEmail}")
        else:
            print("There are no members registered!")

#-----------------------------------------------------------------------------------------------------

    def findAndViewMember(self):
        #self.fancyTerminal.topBanner()

        print("Find and View Member:")
        # May need to add more search option such as name
        memberID = self.validID("Please enter Member ID:\t")
        print() 

        if not self.logicWrapper.existsMemberIDMember(memberID):
            print("This member ID does not exist!")

        member = self.logicWrapper.infoMember(memberID)

        if member is not None:
            print(f"Member Information:\n"
                  f"Member ID: {member.memberID}\n"
                  f"Name: {member.memberName}\n"
                  f"Phone Number: {member.memberPhone}\n"
                  f"Email Address: {member.memberEmail}")
        else:
            print("This member ID does not exist")
        
        editMember = input("Type \"edit\" to modify Member Information:\t").strip()
        print()

        if editMember.lower() == "edit":
            self.editMember(member)

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
        while True:
            print(f"Modifying member with the ID {member.memberID}:\n"
                    f"[1] Name: {member.memberName}\n"
                    f"[2] Phone Number: {member.memberPhone}\n"
                    f"[3] Email Address: {member.memberEmail}")
            select = input("Please select what you would like to modify [1-3]:\t").strip()
            print()

            if select == "1":
                print("Modifying Name:")
                newInfo = input("Please enter new Name:\t").strip()

                updatedMember = Member(memberName = newInfo,
                                       memberPhone = member.memberPhone,
                                       memberEmail = member.memberEmail,
                                       memberID = member.memberID)
            elif select == "2":
                print("Modifying Phone Number:")
                newInfo =  input("Please enter new Phone Number:\t").strip()

                updatedMember = Member(memberName = member.memberName,
                                       memberPhone = newInfo,
                                       memberEmail = member.memberEmail,
                                       memberID = member.memberID)
            elif select == "3":
                print("Modifying Email Address:")
                newInfo =  input("Please enter new Email Address:\t").strip() 

                updatedMember = Member(memberName = member.memberName,
                                       memberPhone = member.memberPhone,
                                       memberEmail = newInfo,
                                       memberID = member.memberID)
            else:
                print("Invalid input, Please try again")

            updatedMember = self.logicWrapper.editMember(updatedMember)

            if updatedMember == "phone":
                print("ERROR: Phone Number enterd already exists!")
            elif updatedMember == "email":
                print("ERROR: Email enterd already exists!")
            elif updatedMember is not None:
                print("Member successfully updated!")
            else:
                print("ERROR: Could not update member!")