
import os # for main menu
from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.branch import Branch

class BranchUI:
    def __init__(self, logicWrapper: LogicWrapper) -> None: #TA approved
        self.logicWrapper = logicWrapper #TA approved
        self.branch = Branch #TA approved

    def clearScreen(self) -> None: # for main menu
        """Removes everything from the terminal"""
        if os.name =="nt":
            os.system("cls")
        else:
            os.system("clear")

    def topBanner(self) -> None:
        """Clears the screan and shows the banner and breadcrumbs on top"""
        self.clearScreen()
        print(
            f"{"-"*56}\n"
            f"|   {" /-/|": <15} {" "*35}|\n"
            f"|   {"/_/ |": <15} THE LIBRARY SYSTEM {" "*16}|\n"
            f"|   {"| |/|": <15} {" "*35}|\n"
            f"|   {"|^| |": <15} {" "*35}|\n"
            f"|   {"|_|/": <14}  BREADCRUMBS COME HERE {" "*13}|\n"
            f"{"-"*56}\n"
            )

    def menuBranch(self):
        while True:
            self.topBanner()
            print(
                "Branches: \n\n"
                "[1] List All Branches\n"
                "[2] View Info on Any Branch \n"
                "[3] List all Copies in Branch \n"
                "[4] Add a New Branch\n"
                "[5] Update Info on an Existing Branch\n "
            )

            choice = input("Please choose an Action [1-5]:\t")
            print()

            if choice == "1":
                self.listBranches()
                break

            elif choice == "2":
                self.infoBranch()
                break

            elif choice == "3":
                self.listCopiesInBranch()
                break

            elif choice == "4":
                self.registerBranch()
                break

            elif choice == "5":
                self.editBranch()
                break

            else:
                print("Invalid input, please try again")


    def listBranches(self):
        """Lists all branches.
        Shows their ID, name and address as well as a modification prompt"""
        
        branchlist: list[branches] = self.logicWrapper.listBranches()
        self.topBanner()
        print("List of all branches: \n")
        print(f"|Branch ID |Branch name{" "*9}|Branch address{" "*6}|")
        print("-"*54)
        for branch in branchlist:
            print(f"|{branch.branchID: <10}|{branch.branchName: <20}|{branch.branchAddress: <20}|")


    def infoBranch(self):
        """Get information about a specific branch"""
        self.listBranches()
        branchID = input("Please enter branch ID for more information: ")
        branch_info = self.logicWrapper.infoBranch(branchID)

        if branch_info == "ID does not exist": # implement error system?
            print("ID does not exist, please try again")
            self.infoBranch()
        else:
            self.topBanner()
            print(
                f"Information for branch with the ID {branch_info.branchID}: \n\n"
                f"|ID:      |{branch_info.branchID: <20}|\n"
                f"|Name:    |{branch_info.branchName: <20}|\n"
                f"|Address: |{branch_info.branchAddress: <20}|\n"
                f"|Zip code:|{branch_info.branchZip: <20}|"
                )    


    def listCopiesInBranch(self):
        """list of all physical copies at a particular branch"""
        self.listBranches()
        branchID = input("Please enter branch ID: ")
        
        branch: Branch = self.logicWrapper.infoBranch(branchID)
        branchCopies: list[physicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)

        self.topBanner()
        print(f"All physical copies at: {branch.branchName}\n")
        print(f"|Copy ID |Title{" "*9}|Status{" "*22}|")
        print("-"*54)
        for copy in branchCopies:
            print(f"|{copy.copyID: <8}|{copy.copyOfBookID: <14}|{copy.copyLoc: <28}|")


    def registerBranch(self):
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        
        print("Add a new branch: ")


        branch = Branch(branchName = input("Name of branch: ").strip(), #TA approved
            branchAddress = input("Address of branch: ").strip(), #TA approved
            branchZip = input("Branch zip code: ").strip()) #TA approved
     
        newBranch = self.logicWrapper.registerBranch(branch)

        if newBranch is not None:
            self.topBanner()
            print("Branch successfully added!\n")
            print(
                f" |ID:      |{newBranch.branchID: <20}|\n",
                f"|Name:    |{newBranch.branchName: <20}|\n",
                f"|Address: |{newBranch.branchAddress: <20}|\n",
                f"|Zip code:|{newBranch.branchZip: <20}|"
                )
        else:
            print("Could not create new Branch") ## maybe make a couple of reasons for why it failed


    def editBranch(self):
        """Modify branch info"""
        self.topBanner()
        print("Update info on an existing branch")
        self.listBranches()
        branchID = input("Please enter branch ID to modify: ")

        branch: Branch = self.logicWrapper.infoBranch(branchID)

        self.topBanner()
        while True:
            print(
                f"Modifying branch with the ID {branch.branchID}:\n\n"
                f"[1] Name: {branch.branchName} \n"
                f"[2] Address: {branch.branchAddress}\n"
                f"[3] Zip Code: {branch.branchZip} \n"
                )
            selection = input("Please Select What You Would Like to Modify [1-3]: ")

            if selection in ("1", "2", "3"):
                if selection == "1":
                    change = input("Please enter new name: ")
                    branch.branchName = change
                elif selection == "2":
                    change = input("Please enter new Address: ")
                    branch.branchAddress = change
                else:
                    change = input("Please enter new Zip Code: ")
                    branch.branchZip = change
                editedBranch = self.logicWrapper.editBranch(branch)

                self.topBanner()
                print(f"Information Successfully Updated!")
                print()
                self.logicWrapper.infoBranch(editedBranch)

            elif selection.lower() == "q":
                break
            
            else:
                self.topBanner()
                print("Wrong input, try again")
                print()