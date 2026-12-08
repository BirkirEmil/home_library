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
            self.fancyTerminal.bannerClear()

            print("Member:\n"
                  "[1] Register New Member\n"
                  "[2] Find and View Member\n"
                  "[3] List All Members")
            
            try:
                choice: int = self._promt("Please choose an action [1-2]:\t")
                print()

                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.registerMember()
                    break
                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.findAndViewMember()
                    break   
                elif choice == "3":
                    self.fancyTerminal.bannerClear()
                    self.listMembers()
                else:
                    print("Invalid input, Please try again")

            except QuitInput:
                self.menuMainMenu()

#-----------------------------------------------------------------------------------------------------

    def registerMember(self) -> None:
        """"""
        print("Register New Member:")
        try:
            member = Member(memberName = self._prompt("Name of Member:\t"),
                        memberPhone = self._prompt("Phone Number:\t"),
                        memberEmail = self._prompt("Email Address:\t"))
        except QuitInput:
            self.menuMember()

            try:
                newMember = self.logicWrapper.registerMember(member)

                if member is not None:
                    print("Member successfully added!")
                    print()

                    print(
                    f"│ ID:           │ {member.memberID: <18}│\n" ## needs to be tested
                    f"│ Name:         │ {member.memberName: <18}│\n"
                    f"│ Phone Number: │ {member.memberPhone: <18}│\n"
                    f"│ Email Address:│ {member.memberEmail: <18}│"
                    )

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
        """"""
        print("Find and View Member:")
        # May need to add more search option such as name ## yeah I think so
        try:
            memberID: str = self._prompt("Please enter Member ID: ")
        except QuitInput:
            self.menuMember()
        if not memberID.isdigit():
            self.fancyTerminal.resetAfterError("Wrong input, try again")
            self.findAndViewMember()

        if not self.logicWrapper.existsMemberIDMember(memberID): ## needs to be handled in the data layer
            print("This member ID does not exist!")


        if member is not None:
            print(
                f"Information for {member.memberName} \n\n"
                f"┌{"─"*20}┬{"─"*47}┐\n"
                f"│ {"Member ID:": <19}│ {member.memberID: <46}│\n"
                f"│ {"Name:": <19}│ {member.memberName: <46}│\n"
                f"│ {"Phone Number:": <19}│ {member.memberPhone: <46}│\n"
                f"│ {"Email Address:": <19}│ {member.memberEmail: <46}│\n"
                f"└{"─"*20}┴{"─"*47}┘\n"
                )
            
        else:
            print("This member ID does not exist") ## needs to happen in data layer
        
        editMember = input("Type \"edit\" to modify Member Information:\t").strip() ## why not accessible in the menu?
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
            try:
                selection = self._prompt("Please select what you would like to modify [1-3]: ")
            except QuitInput:
                self.menuMember()

                if selection == "1":
                    print("Modifying Name:") ## not needed?
                    try: ## repeat this
                        newInfo = self._prompt("Please enter new Name: ")
                    except QuitInput:
                        self.editMember()
                    updatedMember = Member(memberName = newInfo, ## look at how i did it
                                        memberPhone = member.memberPhone,
                                        memberEmail = member.memberEmail,
                                        memberID = member.memberID)
                elif selection == "2":
                    print("Modifying Phone Number:") ## not needed?
                    try:
                    newInfo = self._prompt("Please enter new Phone Number: ")
                except AlreadyExistsError:
                    print(AlreadyExistsError)
                except QuitInput:
                        self.editMember()

                    updatedMember = Member(memberName = member.memberName,
                                        memberPhone = newInfo,
                                        memberEmail = member.memberEmail,
                                        memberID = member.memberID)
                elif selection == "3":
                    print("Modifying Email Address:") ## not needed?
                    newInfo =  input("Please enter new Email Address:\t").strip() 

                    updatedMember = Member(memberName = member.memberName,
                                        memberPhone = member.memberPhone,
                                        memberEmail = newInfo,
                                        memberID = member.memberID)
                else:
                    self.fancyTerminal.bannerClear()
                    print("Wrong input, try again")
                    print()

            updatedMember = self.logicWrapper.editMember(updatedMember)

            if updatedMember == "phone": ## needs to be handled in data layer or logic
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