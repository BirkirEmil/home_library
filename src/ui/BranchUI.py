#from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.branch import Branch
#from models.exceptions import LibraryError, QuitInput

class BranchUI:
    #def __init__(self, _promt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None: #TA approved
        #self.menuMainMenu: Callable = menuMainMenu
        #self._promt: Callable = _promt
        #self.fancyTerminal: FancyTerminal = fancyTerminal
        #self.logicWrapper: LogicWrapper = logicWrapper #TA approved
    #    pass
    def __init__(self):
        pass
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
                choice: int = self._promt("Please choose an Action [1-5]: ")
                print()

                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.listBranches()
                    break

                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.infoBranch()
                    break

                elif choice == "3":
                    self.fancyTerminal.bannerClear()
                    self.listCopiesInBranch()
                    break

                elif choice == "4":
                    self.fancyTerminal.bannerClear()
                    self.registerBranch()
                    break

                elif choice == "5":
                    self.fancyTerminal.bannerClear()
                    self.editBranch()
                    break
            
                else:
                    print("Invalid input, please try again")

            except QuitInput:
                self.menuMainMenu()

            


    def _printBranches(self) -> None:
            branchlist: list[Branches] = self.logicWrapper.listBranches()
            
            print("List of all branches: \n")
            print(f"│ {"Branch ID": <9}│ {"Branch name": <24}│ {"Branch address": <30}│")
            print(f"├{"─"*10}┼{"─"*25}┼{"─"*31}┤")
            for branch in branchlist:
                print(f"│ {branch.branchID: <9}│ {branch.branchName: <24}│ {branch.branchAddress: <30}│")


    def listBranches(self) -> None:
        """Lists all branches.
        Shows their ID, name and address as well as a modification prompt"""
        self.fancyTerminal.bannerClear()
        while True:
            self._printBranches()
            input("Press anything to go back: ")
            self.menuBranch()


    def infoBranch(self) -> None:
        """Get information about a specific branch"""
        while True:
            self._printBranches()
            try:
                branchID: int = self._promt("Please enter branch ID for more information: ")
                isInteger: int = int(branchID)
            
                branch_info: Branch = self.logicWrapper.infoBranch(branchID)
                if branch_info == "ID does not exist": 
                    self.fancyTerminal.resetAfterError("ID does not exist, please try again")
                    self.infoBranch()
                else:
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
                    input("Press anything to go back: ")
                    self.menuBranch()

            except QuitInput:
                self.menuBranch()
            except ValueError:
                self.fancyTerminal.resetAfterError("Wrong input, try again")



    def listCopiesInBranch(self) -> None:
        """list of all physical copies at a particular branch"""
        
        while True:
            self._printBranches()
            try:
                branchID = self._promt("Please enter branch ID: ")
                isInteger: int = int(branchID)

                branch: Branch = self.logicWrapper.infoBranch(branchID)
                if branch == "ID does not exist": 
                    self.fancyTerminal.resetAfterError("ID does not exist, please try again")
                    self.listCopiesInBranch()
                else:
                    branchCopies: list[PhysicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)
                    
                    if not branchCopies:
                        self.fancyTerminal.resetAfterError("Branch does not have physical copies yet")
                        input("Press anything to go back to the branch menu: ")
                        self.menuBranch()
                    else:
                        self.fancyTerminal.bannerClear()
                        print(f"All physical copies at: {branch.branchName}\n")
                        
                        print(f"│ {"Copy ID": <9}│ {"Title": <44}│ {"Status": <10}│")
                        print(f"├{"─"*10}┼{"─"*45}┼{"─"*11}┤")
                        for copy in branchCopies:
                            print(f"│ {copy.copyID:<9}│ {copy.copyTitle:<44}│ {copy.copyStatus:<10}│")
                        
                        print()
                        choice: any = input("Press anything to go back: ")
                        self.fancyTerminal.bannerClear()
                        self.menuBranch()

            except QuitInput:
                self.menuBranch()
            except ValueError:
                self.fancyTerminal.resetAfterError("Wrong input, try again")




    def registerBranch(self) -> None:
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        
        print("Add a new branch: ")
        try:
            branch: Branch = Branch(branchName = self._promt("Name of branch: "), #TA approved
                branchAddress = self._promt("Address of branch: ").strip(), #TA approved
                branchZip = self._promt("Branch zip code: ").strip()) #TA approved
        
            try:
                newBranch: Branch = self.logicWrapper.registerBranch(branch)

                if newBranch.branchID is not None:
                    self.fancyTerminal.topBanner()
                    print(f"{newBranch.branchName} successfully added!\n")
                    print(
                        f"│ ID:      │ {newBranch.branchID: <18}│\n"
                        f"│ Name:    │ {newBranch.branchName: <18}│\n"
                        f"│ Address: │ {newBranch.branchAddress: <18}│\n"
                        f"│ Zip code:│ {newBranch.branchZip: <18}│"
                        )
                    print()
                    choice: any = input("Press anything to go back: ")
                    self.fancyTerminal.bannerClear()
                    self.menuBranch()
                else:
                    self.fancyTerminal.resetAfterError("Incorrect zip code format")
                    self.registerBranch()

            except FileNotFoundError as error: # does this work as intended?
                self.fancyTerminal.resetAfterError(error)
        except QuitInput:
                self.menuBranch()


    def editBranch(self) -> None:
        """Modify branch info"""
        print("Update info on an existing branch")
        self._printBranches()
        try:
            branchID: int = self._promt("Please enter branch ID to modify: ")

            branch: Branch = self.logicWrapper.infoBranch(branchID)
            if branch == "ID does not exist": 
                        self.fancyTerminal.resetAfterError("ID does not exist, please try again")
                        self.infoBranch()
            else:
                self.fancyTerminal.bannerClear()
                while True:
                    print(
                        f"Modifying branch with the ID {branch.branchID}:\n\n"
                        f"[1] Name: {branch.branchName} \n"
                        f"[2] Address: {branch.branchAddress}\n"
                        f"[3] Zip Code: {branch.branchZip} \n"
                        )
                    try:
                        selection: int = self._promt("Please Select What You Would Like to Modify [1-3]: ")

                        if selection in ("1", "2", "3"): # lots of repetition here
                            if selection == "1":
                                try:
                                    change: str = self._promt("Please enter new name: ")
                                    branch.branchName = change
                                except QuitInput:
                                    self.menuBranch()
                            elif selection == "2":
                                try:
                                    change: str = self._promt("Please enter new Address: ")
                                    branch.branchAddress = change
                                except QuitInput:
                                    self.menuBranch()
                            else:
                                try:
                                    change: str = self._promt("Please enter new Zip Code: ")
                                    branch.branchZip = change
                                except QuitInput:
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
                        self.menuBranch()
        except QuitInput:
            self.menuBranch()