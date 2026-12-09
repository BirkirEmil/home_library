#from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.branch import Branch
from models.exceptions import LibraryError, NotFoundError, QuitInput
#from typing import Callable

class BranchUI:
    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None: #TA approved
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper #TA approved

    def menuBranch(self) -> None:
        while True:
            self.fancyTerminal.bannerClear()
            print(
                "Branches: \n\n"
                "[1] List All Branches\n"
                "[2] View Info on Any Branch \n"
                "[3] List all Copies in Branch \n"
                "[4] Add a New Branch\n"
                "[5] Update Info on an Existing Branch\n "
            )

            try:
                choice: str = self._prompt("Please choose an Action [1-5]: ")
                print()

                if choice == "1":
                    self.fancyTerminal.addCrumb("List")
                    self.fancyTerminal.bannerClear()
                    self.listBranches()
                    break

                elif choice == "2":
                    self.fancyTerminal.addCrumb("Info")
                    self.fancyTerminal.bannerClear()
                    self.infoBranch()
                    break

                elif choice == "3":
                    self.fancyTerminal.addCrumb("Copies")
                    self.fancyTerminal.bannerClear()
                    self.listCopiesInBranch()
                    break

                elif choice == "4":
                    self.fancyTerminal.addCrumb("Register")
                    self.fancyTerminal.bannerClear()
                    self.registerBranch()
                    break

                elif choice == "5":
                    self.fancyTerminal.addCrumb("Edit")
                    self.fancyTerminal.bannerClear()
                    self.editBranch()
                    break
            
                else:
                    print("Invalid input, please try again")

            except QuitInput:
                self.menuMainMenu()


    def _printBranches(self) -> None:
            branchlist: list[Branch] = self.logicWrapper.listBranches()
            
            print("List of all branches: \n")
            print(
                f"┌{"─"*10}┬{"─"*25}┬{"─"*31}┐\n"
                f"│ {"Branch ID": <9}│ {"Branch name": <24}│ {"Branch address": <30}│"
                )
            print(f"├{"─"*10}┼{"─"*25}┼{"─"*31}┤")
            for branch in branchlist:
                print(f"│ {branch.branchID: <9}│ {branch.branchName: <24}│ {branch.branchAddress: <30}│")
            print(f"└{"─"*10}┴{"─"*25}┴{"─"*31}┘")

    def _branchEdit(self, branch: Branch) -> None:
        while True:
            print(
                f"Modifying branch with the ID {branch.branchID}:\n\n"
                f"[1] Name: {branch.branchName} \n"
                f"[2] Address: {branch.branchAddress}\n"
                f"[3] Zip Code: {branch.branchZip} \n"
                )
            try:
                selection: str = self._prompt("Please Select What You Would Like to Modify [1-3]: ")
                if selection in ("1", "2", "3"):
                    if selection == "1":
                        try:
                            change: str = self._prompt("Please enter new name: ")
                            branch.branchName = change
                        except QuitInput:
                            self.fancyTerminal.removeCrumb()
                            self.menuBranch()
                    elif selection == "2":
                        try:
                            change: str = self._prompt("Please enter new Address: ")
                            branch.branchAddress = change
                        except QuitInput:
                            self.fancyTerminal.removeCrumb()
                            self.menuBranch()
                    else:
                        try:
                            change: str = self._prompt("Please enter new Zip Code: ")
                            branch.branchZip = change
                        except QuitInput:
                            self.fancyTerminal.removeCrumb()
                            self.menuBranch()
                    editedBranch: Branch = self.logicWrapper.editBranch(branch)
                    self.fancyTerminal.bannerClear()
                    print(f"Information Successfully Updated!")
                    print()
                    self.logicWrapper.infoBranch(editedBranch)
                else:
                    self.fancyTerminal.bannerClear()
                    print("Wrong input, try again")
                    print()
            except QuitInput:
                self.fancyTerminal.removeCrumb()
                self.menuBranch()


    def listBranches(self) -> None:
        """Lists all branches.
        Shows their ID, name and address as well as a modification prompt"""
        self.fancyTerminal.bannerClear()
        while True:
            self._printBranches()
            input("Press 'Enter' to go back: ")
            self.fancyTerminal.removeCrumb()
            self.menuBranch()


    def infoBranch(self) -> None:
        """Get information about a specific branch"""
        while True:
            self._printBranches()
            try:
                branchID: str = self._prompt("Please enter branch ID for more information: ")
            except QuitInput:
                self.fancyTerminal.removeCrumb()
                self.menuBranch()
            if branchID.isdigit():
                try:
                    branch_info: Branch = self.logicWrapper.infoBranch(branchID)
                    self.fancyTerminal.bannerClear()
                    print(
                        f"Information for {branch_info.branchName} \n\n"
                        f"┌{"─"*20}┬{"─"*47}┐\n"
                        f"│ {"ID:": <19}│ {branch_info.branchID: <46}│\n"
                        f"│ {"Name:": <19}│ {branch_info.branchName: <46}│\n"
                        f"│ {"Address:": <19}│ {branch_info.branchAddress: <46}│\n"
                        f"│ {"Zip code:": <19}│ {branch_info.branchZip: <46}│\n"
                        f"└{"─"*20}┴{"─"*47}┘\n"
                        )
                    print()
                    try:
                        choice = self._prompt("Do you want to edit branch? y/n ")
                    except QuitInput:
                        self.fancyTerminal.removeCrumb()
                        self.menuBranch()
                    if choice.lower() == "y":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("Edit")
                        self.fancyTerminal.bannerClear()
                        self._branchEdit(branch_info)
                    else:
                        self.fancyTerminal.removeCrumb()
                        self.menuBranch()
                except NotFoundError as error:
                    self.fancyTerminal.resetAfterError(error)
                    self.listCopiesInBranch()
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
            


    def listCopiesInBranch(self) -> None:
        """list of all physical copies at a particular branch"""
        while True:
            self._printBranches()
            try:
                branchID: str = self._prompt("Please enter branch ID: ")
            except QuitInput:
                self.fancyTerminal.removeCrumb()
                self.menuBranch()
            if not branchID.isdigit():
                self.fancyTerminal.resetAfterError("Wrong input, try again")
            try:
                branch: Branch = self.logicWrapper.infoBranch(branchID)
                branchCopies: list[PhysicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)
                if not branchCopies:
                    self.fancyTerminal.resetAfterError("Branch does not have physical copies yet")
                    input("Press 'Enter' to go back to the branch menu: ")
                    self.fancyTerminal.removeCrumb()
                    self.menuBranch()
                else:
                    self.fancyTerminal.bannerClear()
                    print(
                        f"All physical copies at: {branch.branchName}\n\n"
                        f"┌{"─"*10}┬{"─"*45}┬{"─"*11}┐\n"
                        f"│ {"Copy ID": <9}│ {"Title": <44}│ {"Status": <10}│\n"
                        f"├{"─"*10}┼{"─"*45}┼{"─"*11}┤"
                        )
                    for copy in branchCopies:
                        print(f"│ {copy.copyID:<9}│ {copy.copyTitle:<44}│ {copy.copyStatus:<10}│")
                    print(f"└{"─"*10}┴{"─"*45}┴{"─"*11}┘\n")
                    print()
                    input("Press 'Enter' to go back: ")
                    self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    self.menuBranch()
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                self.listCopiesInBranch()
                
            

    def registerBranch(self) -> None:
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        print("Add a new branch: ")
        try:
            branch: Branch = Branch(branchName = self._prompt("Name of branch: "), #TA approved
                branchAddress = self._prompt("Address of branch: "), #TA approved
                branchZip = self._prompt("Branch zip code: ")) #TA approved
        except QuitInput:
                self.fancyTerminal.removeCrumb()
                self.menuBranch()
        try:
            newBranch: Branch = self.logicWrapper.registerBranch(branch)
        except FileNotFoundError as error: # does this work as intended?
            self.fancyTerminal.resetAfterError(error)
        if newBranch.branchID is not None:
            self.fancyTerminal.bannerClear()
            print(f"{newBranch.branchName} successfully added!\n")
            print(
                f"┌{"─"*18}┬{"─"*49}┐\n"
                f"│ {"ID:": <17}│ {newBranch.branchID: <48}│\n"
                f"│ {"Name:": <17}│ {newBranch.branchName: <48}│\n"
                f"│ {"Address:": <17}│ {newBranch.branchAddress: <48}│\n"
                f"│ {"Zip code:": <17}│ {newBranch.branchZip: <48}│\n"
                f"└{"─"*18}┴{"─"*49}┘\n"
                )
            print()
            input("Press 'Enter' to go back: ")
            self.fancyTerminal.removeCrumb()
            self.fancyTerminal.bannerClear()
            self.menuBranch()
        else:
            self.fancyTerminal.resetAfterError("Incorrect zip code format")
            self.registerBranch()
        
        


    def editBranch(self) -> None:
        """Modify branch info"""
        print("Update info on an existing branch")
        self._printBranches()
        try:
            branchID: str = self._prompt("Please enter branch ID to modify: ")
        except QuitInput:
            self.fancyTerminal.removeCrumb()
            self.menuBranch()
        try:
            branch: Branch = self.logicWrapper.infoBranch(branchID)
        except NotFoundError as error:
            self.fancyTerminal.resetAfterError(error)
            input("Press 'Enter' to go back: ")
            self.fancyTerminal.removeCrumb()
            self.menuBranch()
        self.fancyTerminal.bannerClear()
        self._branchEdit(branch)