from models.member import Member
from logic.LogicWrapper import LogicWrapper


class MemberUI:
    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper

#-----------------------------------------------------------------------------------------------------

    def validID(self, inputs: str) -> int | None: ## depricated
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
            self.fancyTerminal.bannerClear()

            print("Member:\n"
                  "[1] Register New Member\n" ## missing options
                  "[2] Find and View Member")
            try:
                choice = self._prompt("Please choose an action [1-2]:")
                print()

                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.registerMember()
                    break
                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.findAndViewMember()
                    break   
                else:
                    print("Invalid input, Please try again")
            
            except QuitInput:
                self.menuMainMenu()

#-----------------------------------------------------------------------------------------------------

    def registerMember(self):
        """"""
        print("Register New Member:")
        try:
            member = Member(memberName = self._prompt("Name of Member:\t"),
                        memberPhone = self._prompt("Phone Number:\t"),
                        memberEmail = self._prompt("Email Address:\t"))
        except QuitInput:
            self.menuMember()

        member = self.logicWrapper.registerMember(member)

        # not sure if works? / the logicwraper sould do this? ## no, all these error checks should be handled by the data/logic layer
        if member == "phone":
            print("ERROR: Phone Number enterd already exists!")
        elif member == "email":
            print("ERROR: Email enterd already exists!")
        elif member is not None:
            print("Member successfully added!")
            print()
            print(
                f"│ ID:           │ {member.memberID: <18}│\n" ## needs to be tested
                f"│ Name:         │ {member.memberName: <18}│\n"
                f"│ Phone Number: │ {member.memberPhone: <18}│\n"
                f"│ Email Address:│ {member.memberEmail: <18}│"
                )
        else:
            print("ERROR: Member already exists!") ## needs to be handled differently

#-----------------------------------------------------------------------------------------------------
        
    def listMembers(self): #Addmin ## just copy my _printBranches helper function
        """"""

        print("All Members:")
        members = self.logicWrapper.listMembers()

        if members is not None:
            # May want to do the print below bold if time alowes
            print("MEMBER ID\t|\tFULL NAME\t|\tPHONE NUMBER\t|\tEMAIL ADDRESS")
            for member in members:
                print(f"{member.memberID}\t|\t{member.memberName}\t|\t{member.memberPhone}\t|\t{member.memberEmail}") ## i doubt we need t strings
        else:
            print("There are no members registered!") ## should happen in data layer

#-----------------------------------------------------------------------------------------------------

    def findAndViewMember(self):
        """"""

        print("Find and View Member:")
        # May need to add more search option such as name ## yeah I think so
        try:
            memberID = self._prompt("Please enter Member ID: ")
        except QuitInput:
            self.menuMember()
        if not memberID.isdigit():
            self.fancyTerminal.resetAfterError("Wrong input, try again")
            self.findAndViewMember()

        if not self.logicWrapper.existsMemberIDMember(memberID): ## needs to be handled in the data layer
            print("This member ID does not exist!")

        member = self.logicWrapper.infoMember(memberID)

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

#-----------------------------------------------------------------------------------------------------

    def editMember(self, member: Member):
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
                    newInfo =  input("Please enter new Phone Number:\t").strip()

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