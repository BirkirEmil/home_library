from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.branch import Branch

class BranchUI:
    def __init__(self, menuMainMenu: MainMenuUI, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None: #TA approved
        self.menuMainMenu: MainMenuUI = menuMainMenu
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

            choice: int = input("Please choose an Action [1-5]:\t")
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
            
            elif choice.lower() == "q":
                self.menuMainMenu()

            else:
                print("Invalid input, please try again")


    def _printBranches(self) -> None:
            branchlist: list[Branches] = self.logicWrapper.listBranches()
            
            print("List of all branches: \n")
            print(f"│{"Branch ID": <10}│{"Branch name": <25}│{"Branch address": <28}│")
            print("─"*67)
            for branch in branchlist:
                print(f"│{branch.branchID: <10}│{branch.branchName: <25}│{branch.branchAddress: <28}│")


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
            branchID: int = input("Please enter branch ID for more information: ")
            try:
                isInteger: int = int(branchID)
            
                branch_info: Branch = self.logicWrapper.infoBranch(branchID)
                if branch_info == "ID does not exist": 
                    self.fancyTerminal.clearScreen()
                    print("ID does not exist, please try again")
                    self.infoBranch()
                else:
                    self.fancyTerminal.bannerClear()
                    print(
                        f"Information for {branch_info.branchName} \n\n"
                        f"{"─"*67}\n"
                        f"│{"ID:": <20}│{branch_info.branchID: <44}│\n"
                        f"│{"Name:": <20}│{branch_info.branchName: <44}│\n"
                        f"│{"Address:": <20}│{branch_info.branchAddress: <44}│\n"
                        f"│{"Zip code:": <20}│{branch_info.branchZip: <44}│\n"
                        f"{"─"*67}\n"
                        )
                    print()
                    input("Press anything to go back: ")
                    self.menuBranch()

            except ValueError:
                if branchID.lower() == "q":
                    self.menuBranch()
                
                else:
                    self.fancyTerminal.bannerClear()
                    print("Wrong input, try again")
                    print()



    def listCopiesInBranch(self) -> None:
        """list of all physical copies at a particular branch"""
        
        while True:
            self._printBranches()
            branchID = input("Please enter branch ID: ")
            try:
                isInteger: int = int(branchID)

                branch: Branch = self.logicWrapper.infoBranch(branchID)
                branchCopies: list[PhysicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)
                
                if not branchCopies:
                    print("ID does not exist, please try again")
                    self.listCopiesInBranch()
                else:
                    self.fancyTerminal.bannerClear()
                    print(f"All physical copies at: {branch.branchName}\n")
                    header: str = f"│{"Copy ID": <10}│{"Title": <45}│{"Status": <8}│"
                    print(header)
                    print("─"*len(header))
                    for copy in branchCopies:
                        print(f"│{copy.copyID:<10}│{copy.copyTitle:<45}│{copy.copyStatus:<8}│")
                    
                    print()
                    choice: any = input("Press anything to go back: ")
                    self.fancyTerminal.bannerClear()
                    self.menuBranch()

            except ValueError:
                if branchID.lower() == "q":
                    self.menuBranch()
                
                else:
                    self.fancyTerminal.bannerClear()
                    print("Wrong input, try again")
                    print()




    def registerBranch(self) -> None:
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        
        print("Add a new branch: ")


        branch: Branch = Branch(branchName = input("Name of branch: ").strip(), #TA approved
            branchAddress = input("Address of branch: ").strip(), #TA approved
            branchZip = input("Branch zip code: ").strip()) #TA approved
     
        newBranch: Branch = self.logicWrapper.registerBranch(branch)

        if newBranch.branchID is not None:
            self.fancyTerminal.topBanner()
            print(f"{newBranch.branchName} successfully added!\n")
            print(
                f"│ID:      │{newBranch.branchID: <20}│\n"
                f"│Name:    │{newBranch.branchName: <20}│\n"
                f"│Address: │{newBranch.branchAddress: <20}│\n"
                f"│Zip code:│{newBranch.branchZip: <20}│"
                )
        else:
            print("Could not create new Branch") ## maybe make a couple of reasons for why it failed


    def editBranch(self) -> None:
        """Modify branch info"""
        self.fancyTerminal.topBanner()
        print("Update info on an existing branch")
        self._printBranches()
        branchID: int = input("Please enter branch ID to modify: ")

        branch: Branch = self.logicWrapper.infoBranch(branchID)

        self.fancyTerminal.topBanner()
        while True:
            print(
                f"Modifying branch with the ID {branch.branchID}:\n\n"
                f"[1] Name: {branch.branchName} \n"
                f"[2] Address: {branch.branchAddress}\n"
                f"[3] Zip Code: {branch.branchZip} \n"
                )
            selection: int = input("Please Select What You Would Like to Modify [1-3]: ")

            if selection in ("1", "2", "3"):
                if selection == "1":
                    change: str = input("Please enter new name: ")
                    branch.branchName = change
                elif selection == "2":
                    change: str = input("Please enter new Address: ")
                    branch.branchAddress = change
                else:
                    change: str = input("Please enter new Zip Code: ")
                    branch.branchZip = change
                editedBranch: Branch = self.logicWrapper.editBranch(branch)

                self.fancyTerminal.topBanner()
                print(f"Information Successfully Updated!")
                print()
                self.logicWrapper.infoBranch(editedBranch)

            elif selection.lower() == "q":
                break
            
            else:
                self.fancyTerminal.topBanner()
                print("Wrong input, try again")
                print()