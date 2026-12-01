from src.models.branch import Branch

class BranchLogic:
    def __init__(self):
        raise
    def regBranch(self):
        print("Add a new branch:\t")
        branch_name = input("Name of branch:\t").strip()
        branch_address = input("Address of branch:\t").strip()
        branch_zip = input("Branch zip code:\t").strip()
        print("Branch successfully added!")
        return branch_name, branch_address, branch_zip

        print("\nBranch successfully added!\n")
        print(f"Branch ID: {branch_id}")
        print(f"Name of branch: {branch_name}")
        print(f"Address of branch: {branch_address}")
        print(f"Branch zip code: {branch_zip}")
        
    def listBranches(self):
        print("List of All Branches: ")
        
        raise
    def infoBranch(self):
        raise
    def editBranch(self):
        raise


