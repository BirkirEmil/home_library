from models.member import Member
from logic.LogicWrapper import LogicWrapper
from models.exceptions import LibraryError, QuitInput, AlreadyExistsError

class MemberUI:
    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper

#-----------------------------------------------------------------------------------------------------

    def _editMember(self, member: Member) -> None:
        """When called upon will allow the user to edit name, phone number and email for a spesific member."""
        inMotion = True
        while inMotion:
            self.fancyTerminal.bannerClear()
            print(f"Modifying member with the ID {member.memberID}:\n\n"
                  f"[1] Name: {member.memberName}\n"
                  f"[2] Phone Number: {member.memberPhone}\n"
                  f"[3] Email Address: {member.memberEmail}\n")

            selection: str = self._prompt("Please select what you would like to modify [1-3]: ")
            
            tempMember: Member = Member(memberName = member.memberName,
                                        memberPhone = member.memberPhone,
                                        memberEmail = member.memberEmail,
                                        memberID = member.memberID)

            if selection == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return

            elif selection == "1":
                self.fancyTerminal.bannerClear()
                change: str = self._prompt("Please enter new name: ")
                if change == "back":
                    self.fancyTerminal.removeCrumb()
                    continue
                tempMember.memberName = change
                
            elif selection == "2":
                self.fancyTerminal.bannerClear()
                change: str = self._prompt("Please enter new Phone Number: ")
                if change == "back":
                    self.fancyTerminal.removeCrumb()
                    continue
                tempMember.memberPhone = change
            
            elif selection == "3":
                self.fancyTerminal.bannerClear()
                change: str = self._prompt("Please enter new Email Address: ")
                if change == "back":
                    self.fancyTerminal.removeCrumb()
                    continue
                tempMember.memberEmail = change

            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()
                continue
                
            try:
                updatedMember: Member = self.logicWrapper.editMember(tempMember)
            except ValueError as error:
                self.fancyTerminal.bannerClear()
                self.fancyTerminal.resetAfterError(error)
                self._prompt("Press any key to continue")
                self.fancyTerminal.bannerClear()
                continue

            if updatedMember:
                member = updatedMember
                self.fancyTerminal.bannerClear()
                print("Member successfully updated!\n")
                self._prompt("Press anything to continue")
                self.fancyTerminal.bannerClear()

            else:
                self.fancyTerminal.resetAfterError("Could not update member!")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()

#-----------------------------------------------------------------------------------------------------
        
    def _printMembers(self) -> None:
        """When called upon will print a list of all members."""
        members: list[Member] = self.logicWrapper.listMembers()

# if and else useles?

        if members:
            print(f"┌{"─"*11}┬{"─"*29}┬{"─"*14}┬{"─"*41}┐")
            print(f"│ {"MEMBER ID": <10}│ {"MEMBER NAME": <28}│ {"PHONE NUMBER": <13}│ {"EMAIL ADDRESS": <40}│")
            print(f"├{"─"*11}┼{"─"*29}┼{"─"*14}┼{"─"*41}┤")
            for member in members:
                print(f"│ {member.memberID: <10}│ {member.memberName: <28}│ {member.memberPhone: <13}│ {member.memberEmail: <40}│")
            print(f"└{"─"*11}┴{"─"*29}┴{"─"*14}┴{"─"*41}┘")
        else:
            print("There are no members registered!")

#-----------------------------------------------------------------------------------------------------

    def menuMember(self) -> None:
        """Shows all actions related to member."""
        inMotion = True
        while inMotion:
            self.fancyTerminal.bannerClear()

            print("Member:\n\n"
                  "[1] Register New Member\n"
                  "[2] View Info on Any Member\n"
                  "[3] List All Members\n"
                  "[4] Update Info on an Existing Member\n")
            
            choice: str = self._prompt("Please choose an action [1-4]: ")
            print()

            if choice == "1":
                self.fancyTerminal.addCrumb("Register")
                self.fancyTerminal.bannerClear()
                self.registerMember()

            elif choice == "2":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.findAndViewMember()
 
            elif choice == "3":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listMembers()

            elif choice == "4":
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self.findEditMember()

            elif choice == "back":
                return
            else:
                self.fancyTerminal.resetAfterError("Invalid input, please try again")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()

#-----------------------------------------------------------------------------------------------------

    def registerMember(self) -> None:
        """Creates a new member. Gets information about the new member and sends it to the wrapper."""
        inMotion = True
        while inMotion:
            print("Register New Member: \n")

            memberN: str = self._prompt("Name of Member: ")
            if memberN == "back":
                self.fancyTerminal.removeCrumb()
                return

            memberP: str = self._prompt("Phone Number: ")
            if memberP == "back":
                self.fancyTerminal.removeCrumb()
                return

            memberE: str = self._prompt("Email Address: ")
            if memberE == "back":
                self.fancyTerminal.removeCrumb()
                return

            member: Member = Member(memberName = memberN,
                                    memberPhone = memberP,
                                    memberEmail = memberE)

            try:
                newMember: Member = self.logicWrapper.registerMember(member)
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                #self.registerMember()
                self._prompt("Press any key to continue")
                self.fancyTerminal.bannerClear()
                continue
            
            if newMember:
                self.fancyTerminal.bannerClear()
                print(f"{newMember.memberName} successfully added!")
                print()

                print(f"┌{"─"*16}┬{"─"*30}┐\n"
                        f"│ ID:            │ {newMember.memberID: <29}│\n"
                        f"│ Name:          │ {newMember.memberName: <29}│\n"
                        f"│ Phone Number:  │ {newMember.memberPhone: <29}│\n"
                        f"│ Email Address: │ {newMember.memberEmail: <29}│\n"
                        f"└{"─"*16}┴{"─"*30}┘\n")

                input("Press anything to go back: ")
                self.fancyTerminal.bannerClear()
                self.menuMember()
                inMotion = False                    # do i need?

#-----------------------------------------------------------------------------------------------------

    def findAndViewMember(self) -> None:
        """Get information about a specific member by serching up their id, after werds being able to edit that spisifc member info."""
        inMotion = True
        while inMotion:
            print("Find and View Member: \n")
            self._printMembers()

            print()
            memberID: str = self._prompt("Please enter Member ID: ")
            
            if memberID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return

            #if memberID.isdigit():
            try:
                member = self.logicWrapper.infoMember(memberID)
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                self.registerMember()
                self._prompt("Press any key to continue")
                self.fancyTerminal.bannerClear()
                continue

                if member:
                    self.fancyTerminal.bannerClear()

                    while True:
                        print(f"Information for {member.memberName}: \n\n"
                                f"┌{"─"*20}┬{"─"*47}┐\n"
                                f"│ {"Member ID:": <19}│ {member.memberID: <46}│\n"
                                f"│ {"Name:": <19}│ {member.memberName: <46}│\n"
                                f"│ {"Phone Number:": <19}│ {member.memberPhone: <46}│\n"
                                f"│ {"Email Address:": <19}│ {member.memberEmail: <46}│\n"
                                f"└{"─"*20}┴{"─"*47}┘\n")

                        editMember: str = self._prompt("Type \"edit\" to modify Member Information: ")
                        print()
                        
                        if editMember == "back":
                            self.fancyTerminal.removeCrumb()
                            self.fancyTerminal.bannerClear()
                            return

                        elif editMember.lower() == "edit":
                            self.fancyTerminal.removeCrumb()
                            self.fancyTerminal.addCrumb("Edit")
                            self.fancyTerminal.bannerClear()

                            self._editMember(member)

                            self.fancyTerminal.removeCrumb()
                            self.fancyTerminal.bannerClear()
                            break

                        else:
                            self.fancyTerminal.resetAfterError("Wrong input, try again")
                            input("Press anything to try again: ")
                            self.fancyTerminal.bannerClear()
                            continue
                            
                else:
                    self.fancyTerminal.resetAfterError("This member ID does not exist")
                    input("Press anything to try again: ")
                    self.fancyTerminal.bannerClear()
                    continue

            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()
                continue

#-----------------------------------------------------------------------------------------------------

    def listMembers(self) -> None:
        """Returns a list of all registered members."""
        self.fancyTerminal.bannerClear()
        print("All Members: \n")

        self._printMembers()
        input("\nPress anything to go back: ")
        return
   
#-----------------------------------------------------------------------------------------------------

    def findEditMember(self) -> None:
        """Edit a specific member by serching up their id, modifying their information and saving the new information."""
        inMotion = True
        while inMotion:
            print("Update Info on an Existing Member: \n")
            self._printMembers()
        
            memberID: str = self._prompt("\nPlease enter Member ID: ")

            if memberID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return

            #if memberID.isdigit():
            try:
                member = self.logicWrapper.infoMember(memberID)
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                self.registerMember()
                self._prompt("Press any key to continue")
                self.fancyTerminal.bannerClear()
                continue

                if member:
                    self._editMember(member)

                else:
                    self.fancyTerminal.resetAfterError("This member ID does not exist")
                    input("Press anything to try again: ")
                    self.fancyTerminal.bannerClear()
                    continue

            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()
                continue