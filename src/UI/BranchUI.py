
from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.branch import Branch

class BranchUI:
    def __init__(self, logicWrapper: LogicWrapper): #TA approved
        self.logicWrapper = logicWrapper #TA approved
        self.branch = branch #TA approved

    def menuBranch(self):
        while True:
            print(
                "Branches: \n"
                "[1] List all branches\n"
                "[2] View info on any branch \n"
                "[3] List all copies in branch \n"
                "[4] Add a new branch\n"
                "[5] Update info on an existing branch\n "
            )

            choice = input("Please choose an action [1-5]:\t")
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
                print("Invalid input, Please try again")

    def registerBranch(self):
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        
        print("Add a new branch: ")


        branch = Branch(branchName = input("Name of branch: ").strip(), #TA approved
            branchAddress = input("Address of branch: ").strip(), #TA approved
            branchZip = input("Branch zip code: ").strip()) #TA approved
     
        branch = self.logicWrapper.registerBranch(branch) # sends new info to the logic wrapper and gets saved info back or error

        if branch is not None: #TA approved
            print("Branch successfully added!")
            print(f"\n"
            f"Branch ID: {branchID}\n"
            f"Name of branch: {branchName}\n"
            f"Address of branch: {branchAddress}\n"
            f"Zip of branch: {branchZip}\n"
            )   
        else:
            print("Could not create new Branch") ## maybe make a couple of reasons for why it failed


    def listBranches(self, branches: dict[str, Branch]):
        """Lists all branches and can modify information.
        Shows their ID, name and address as well as a modification prompt"""
        
        branches: list[branches] = self.logicWrapper.listBranches()

        print("List all branches:")
        for branch in branches:
            print(f"|{branch.branchID}|{branch.branchName}|{branch.branchAddress}|")


    def infoBranch(self, branch: Branch):
        """Get information about a specific branch"""
        print(listBranches())
        branchID = input("Please Enter Branch ID for More Information: ")
        branch = self.logicWrapper.infoBranch(branchID)
        print(f"Information for branch with the ID {branch.branchID}: n\
        ID: {branch.branchID} n\
        Name: {branch.branchName} n\
        Address: {branch.branchAddress}n\
        Zip code: {branch.branchZip}")


    def editBranch(self):
        """Modify branch info"""
        print("Update info on an existing branch:")
        print(listBranches())
        branchID = input("Please enter branch ID to modify")

        branch: Branch = self.logicWrapper.getBranch(branchID) # need to figure out how to get model of a particular branch, maybe create getBranch?

        while True: # of þreyttur til þess að láta þetta ganga aftur og aftur þangað til að maður ýtir á q
            infoToChange = input(f"Modifying Branch With the ID {branch.branchID}: n\
            [1] Name: {branch.branchName} n\
            [2] Address: {branch.branchAddress}n\
            [3] Zip Code: {branch.branchZip} n\
            Please Select What You Would Like to Modify [1-3]: ")

            if infoToChange == 1-3: # tékka hvort að þetta actually virkar
                self.logicWrapper.editBranch(infoToChange)
                print(f"Information Successfully Updated!")
            else:
                print("Wrong Input")


    def listCopiesInBranch(self):
        """list of all physical copies at a particular branch"""
        print(listBranches())
        branchID = input("Please enter branch ID: ")
        
        branch: Branch = self.logicWrapper.getBranch(branchID)
        branchCopies: list[physicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)

        print(f"All physical copies at {branch.branchName}")
        for copy in branchCopies:
            print(f"|{physicalCopy.copyID}|{physicalCopy.copyName}|{physicalCopy.copyStatus}|")
