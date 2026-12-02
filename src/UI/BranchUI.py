from models.branch import Branch
from logic.LogicWrapper import LogicWrapper #TA approved - Importað hér bara til að fá type hint

class BranchUI:
    def __init__(self, logicWrapper: LogicWrapper): #TA approved
        self.logicWrapper = logicWrapper #TA approved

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


        branchName: str = input("Name of branch: ").strip()
        branchAddress: str = input("Address of branch: ").strip()
        branchZip: str = input("Branch zip code: ").strip()
        branchID = None

        branch = self.logicWrapper.registerBranch(branchName, branchAddress, branchZip, branchID) # sends new info to the logic wrapper and gets saved info back or error

        if branch is not None:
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
        """Lists all branches is the system.
        Shows their ID, name and address"""
        print("List all branches:")
        for branch in branches:
            branchID: str = self.api.getBranch(ID)
            branchName: str = self.api.getBranch(name)
            branchAddress: str = self.api.getBranch(address)

            print(f"|{branchID}|{branchName}|{branchAddress}|")
        # now i need to call info branch? maybe better to make this into one thing

    def infoBranch(self, branches: dict[str, Branch]):
        """Get information about a specific branch"""
        print(listBranches)
        branchID = input("Please enter branch ID for more info: ")
        # stuff happens
        print(f"Information for branch with the ID {branchID}: n\
        ID: {branchID} n\
        Name: {branchName} n\
        Address: {branchAddress}n\
        Zip code: {branchZip}")

    def editBranch(self):
        """Modify branch info"""
        print("Update info on an existing branch:")
        print(listBranches)
        branchID = input("Please enter branch ID to modify")
        # fetch info for that branch
        while true:
            infoToChange = input(f"Modifying branch with the ID {branchID}: n\
            [1] Name: {branchName} n\
            [2] Address: {branchAddress}n\
            [3] Zip code: {branchZip} n\
            Please select what you would like to modify [1-3]: ")

            change = input(f"Please enter new {foo}: ")

            # need to send data to wrapper so data can be changed

            print(f"{foo} successfully updated!")

    def listCopiesInBranch(self):
        """list of all physical copies at a particular branch"""
        print(listBranches)
        branchID = input("Please enter branch ID: ")
        # get copies in that branch
        print(f"All physical copies at {branchName}")
        for copy in copies:
            copyID: str = self.api.getBranch(ID)
            copyName: str = self.api.getBranch(name)
            copyAddress: str = self.api.getBranch(address)

            print(f"|{copyID}|{copyName}|{copyStatus}|")
