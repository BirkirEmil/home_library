from models.member import Member
from logic.LogicWrapper import LogicWrapper
from models.exceptions import LibraryError, QuitInput

class MemberUI:
    def __init__(self, logicWrapper: LogicWrapper, fancyTerminal: FancyTerminal, _promt: Callable, menuMainMenu: Callable) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper
        self._promt: Callable = _promt

#-----------------------------------------------------------------------------------------------------

    def menuMember(self) -> None:
        while True:
            #self.fancyTerminal.topBanner()

            print("Member:\n"
                  "[1] Register New Member\n"
                  "[2] Find and View Member\n"
                  "[3] List All Members")
            
            try:
                choice: int = self._promt("Please choose an action [1-2]:\t")
                print()

                if choice == "1":
                    #self.fancyTerminal.topBanner()
                    self.registerMember()
                    break
                elif choice == "2":
                    #self.fancyTerminal.topBanner()
                    self.findAndViewMember()
                    break   
                elif choice == "3":
                    #self.fancyTerminal.topBanner()
                    self.listMembers()
                else:
                    print("Invalid input, Please try again")

            except QuitInput:
                self.menuMainMenu()

#-----------------------------------------------------------------------------------------------------

    def registerMember(self) -> None:
        print("Register New Member:")
        try:
            member: Member = Member(memberName = self._promt("Name of Member:\t").strip(),
                                    memberPhone = self._promt("Phone Number:\t").strip(),
                                    memberEmail = self._promt("Email Address:\t").strip())
            print()

            try:
                newMember = self.logicWrapper.registerMember(member)

                if member is not None:
                    print("Member successfully added!")
                    print()

                    print(f"ID: {newMember.memberID}\n"
                          f"Name: {newMember.memberName}\n"
                          f"Phone Number: {newMember.memberPhone}\n"
                          f"Email Address: {newMember.memberEmail}")
                    print()

                    choice: any = input("Press anything to go back: ")
                    self.fancyTerminal.bannerClear()
                    self.menuBranch()
                else:
                    self.fancyTerminal.resetAfterError("Member already exist!")
                    self.registerBranch()

            except AlreadyExistsError as error:
                self.fancyTerminal.resetAfterError(error)
                self.registerMember()
        except QuitInput:
            self.menuMember()

#-----------------------------------------------------------------------------------------------------

    def findAndViewMember(self) -> None:
        print("Find and View Member:")
        try:
            # May need to add more search option such as name
            memberID: str = self._promt("Please enter Member ID:\t")
            print() 
            if memberID.isdigit():

                member = self.logicWrapper.infoMember(memberID)

                if not self.logicWrapper.existsMemberIDMember(memberID):
                    print("This member ID does not exist!")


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
            else:
                print("Wrong input try again")
        except QuitInput:
            self.menuBranch()

#-----------------------------------------------------------------------------------------------------

    # Conected with findAndViewMember
    def editMember(self, member: Member) -> None:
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
                try:
                    newInfo =  input("Please enter new Phone Number:\t").strip()
                except AlreadyExistsError:
                    print(AlreadyExistsError)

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

#-----------------------------------------------------------------------------------------------------
        
    def listMembers(self) -> None: #Addmin

        print("All Members:")
        members = self.logicWrapper.listMembers()

        if members is not None:
            # May want to do the print below bold if time alowes
            print("MEMBER ID\t|\tFULL NAME\t|\tPHONE NUMBER\t|\tEMAIL ADDRESS")
            for member in members:
                print(f"{member.memberID}\t|\t{member.memberName}\t|\t{member.memberPhone}\t|\t{member.memberEmail}")
        else:
            print("There are no members registered!")