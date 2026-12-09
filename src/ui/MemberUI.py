from models.member import Member
from logic.LogicWrapper import LogicWrapper
from models.exceptions import LibraryError, QuitInput, AlreadyExistsError
import re

class MemberUI:
    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper

#-----------------------------------------------------------------------------------------------------

    def _editMember(self, member: Member) -> None:
        """when caled apon will allow the user to edit name, phone number and email for a spicifc member"""
        while True:
            self.fancyTerminal.bannerClear()
            print(f"Modifying member with the ID {member.memberID}:\n\n"
                  f"[1] Name: {member.memberName}\n"
                  f"[2] Phone Number: {member.memberPhone}\n"
                  f"[3] Email Address: {member.memberEmail}\n")
            # try:
                selection = self._prompt("Please select what you would like to modify [1-3]: ")

                if selection == "1":
                    self.fancyTerminal.bannerClear()
                    newInfo = self._prompt("\nPlease enter new Name: ")

                    updatedMember = Member(memberName = newInfo, ## look at how i did it
                                           memberPhone = member.memberPhone,
                                           memberEmail = member.memberEmail,
                                           memberID = member.memberID)

                elif selection == "2":
                    self.fancyTerminal.bannerClear()
                    newInfo = self._prompt("\nPlease enter new Phone Number: ")

                    updatedMember = Member(memberName = member.memberName,
                                           memberPhone = newInfo,
                                           memberEmail = member.memberEmail,
                                           memberID = member.memberID)

                elif selection == "3":
                    self.fancyTerminal.bannerClear()
                    newInfo = self._prompt("\nPlease enter new Email Address: ") 

                    updatedMember = Member(memberName = member.memberName,
                                           memberPhone = member.memberPhone,
                                           memberEmail = newInfo,
                                           memberID = member.memberID)

                else:
                    self.fancyTerminal.resetAfterError("Wrong input, try again")
                    input("Press anything to try again: ")
                    self.fancyTerminal.bannerClear()
                    continue

                updatedMember = self.logicWrapper.editMember(updatedMember)

                if updatedMember is not None:
                    member = updatedMember
                    print("Member successfully updated!")

                else:
                    print("Could not update member!")
                    input("Press anything to try again: ")
                    self.fancyTerminal.bannerClear()
                    continue

            # except QuitInput:
            #     self.fancyTerminal.removeCrumb()
            #     return
            #     #self.menuMember()

#-----------------------------------------------------------------------------------------------------
        
    def _printMembers(self) -> None:
        """when caled apon will print a list of all members"""
        members = self.logicWrapper.listMembers()

        if members is not None:
            #print("List of all members: \n")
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
        """Shows all functions related to member"""
        while True:
            self.fancyTerminal.bannerClear()

            print("Member:\n\n"
                  "[1] Register New Member\n"
                  "[2] View Info on Any Member\n"
                  "[3] List All Members\n"
                  "[4] Update Info on an Existing Member\n")
            
            # try:
            choice: int = self._prompt("Please choose an action [1-4]: ")
            print()

            if choice == "1":
                self.fancyTerminal.addCrumb("Register")
                self.fancyTerminal.bannerClear()
                self.registerMember()
                break
            elif choice == "2":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.findAndViewMember()
                break   
            elif choice == "3":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listMembers()
                break
            elif choice == "4":
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self.findEditMember()
                break
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press anything to try again: ")
                self.fancyTerminal.bannerClear()
                continue

            # except QuitInput:
            #     self.menuMainMenu()

#-----------------------------------------------------------------------------------------------------

    def registerMember(self) -> None:
        """Creates a new member. Gets information about the new member and sends it to the wrapper."""
        inMotion = True
        while inMotion:
            print("Register New Member:")
    
            member = Member(memberName = self._prompt("Name of Member: "),
                            memberPhone = self._prompt("Phone Number: "),
                            memberEmail = self._prompt("Email Address: "))

            try:
                newMember = self.logicWrapper.registerMember(member)
            except AlreadyExistsError as error:
                self.fancyTerminal.resetAfterError(error)
                """"""self._prompt("Press any key to continue")
                continue
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                self.registerMember()
            
                if newMember is not None:
                    self.fancyTerminal.bannerClear()
                    print(f"{newMember.memberName} successfully added!")
                    print()

                    print(f"┌{"─"*19}┬{"─"*50}┐\n"
                            f"│ ID:            │ {newMember.memberID: <18}│\n" ## needs to be tested
                            f"│ Name:          │ {newMember.memberName: <18}│\n"
                            f"│ Phone Number:  │ {newMember.memberPhone: <18}│\n"
                            f"│ Email Address: │ {newMember.memberEmail: <18}│"\n
                            f"└{"─"*19}┴{"─"*50}┘\n")

                    input("Press anything to go back: ")
                    self.fancyTerminal.bannerClear()
                    self.menuMember()
                    inMotion = False

#-----------------------------------------------------------------------------------------------------

    def findAndViewMember(self) -> None:
        """Get information about a specific member by serching up their id, after words being able to edit that spisifc member info"""
        # May need to add more search option such as name ## yeah I think so
        inMotion = True
        while inMotion:
            print("Find and View Member: \n")
            self._printMembers()
            # try:
                print()
                memberID: str = self._prompt("Please enter Member ID: ")
                
                if memberID.isdigit():
                    member = self.logicWrapper.infoMember(int(memberID))

                    if member is not None:
                        self.fancyTerminal.bannerClear()

                        while True:
                            print(f"Information for {member.memberName}: \n\n"
                                  f"┌{"─"*20}┬{"─"*47}┐\n"
                                  f"│ {"Member ID:": <19}│ {member.memberID: <46}│\n"
                                  f"│ {"Name:": <19}│ {member.memberName: <46}│\n"
                                  f"│ {"Phone Number:": <19}│ {member.memberPhone: <46}│\n"
                                  f"│ {"Email Address:": <19}│ {member.memberEmail: <46}│\n"
                                  f"└{"─"*20}┴{"─"*47}┘\n")

                            editMember = self._prompt("Type \"edit\" to modify Member Information: ") ## why not accessible in the menu?
                            print()

                            if editMember.lower() == "edit":
                                self.fancyTerminal.removeCrumb()
                                self.fancyTerminal.addCrumb("Edit")
                                self.fancyTerminal.bannerClear()
                                self._editMember(member)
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
                
                inMotion = False

            # except QuitInput:
            #     self.fancyTerminal.removeCrumb()
            #     self.menuMember()

#-----------------------------------------------------------------------------------------------------

    def listMembers(self) -> None: #Addmin
        """list of all members"""
        self.fancyTerminal.bannerClear()
        print("All Members: \n")

        while True:
            self._printMembers()
            input("\nPress anything to go back: ")
            self.menuMember()
   
#-----------------------------------------------------------------------------------------------------

    def findEditMember(self) -> None:
        """edit a specific member by serching up their id."""
        inMotion = True
        while inMotion:
            print("Edit Member: \n")
            self._printMembers()
        
            # try:
                memberID: str = self._prompt("\nPlease enter Member ID: ")

                if memberID.isdigit():
                    member = self.logicWrapper.infoMember(int(memberID))

                    if member is not None:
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
                
                inMotion = False

            # except QuitInput:
            #     self.menuMember()


            