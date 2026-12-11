from typing import Callable, TYPE_CHECKING

from models.branch import Branch
from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError

if TYPE_CHECKING:
    from ui.Terminal import FancyTerminal
    from logic.LogicWrapper import LogicWrapper


class BranchUI:
    """Displays the user's branch-related options in the system, such as 
    registering a branch, editing and viewing information related to them"""

    def __init__(
        self,
        _prompt: Callable,
        menuMainMenu: Callable,
        fancyTerminal: FancyTerminal,
        logicWrapper: LogicWrapper
        ) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper

    def menuBranch(self) -> None:
        """Loads menu for branch. In branch menu you can register
        new branches, update existing info on any branch, and 
        list all branches and all copies in any branch
        """
        while True:
            self.fancyTerminal.bannerClear()
            print(
                "Branches: \n\n"
                "[1] List All Branches\n"
                "[2] View Info on Any Branch \n"
                "[3] List all Copies in Branch \n"
                "[4] Register a New Branch\n"
                "[5] Update Info on an Existing Branch\n "
            )

            choice: str = self._prompt("Please choose an Action [1-5]: ")
            print()

            if choice == "1":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listBranches()

            elif choice == "2":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.infoBranch()

            elif choice == "3":
                self.fancyTerminal.addCrumb("Copies")
                self.fancyTerminal.bannerClear()
                self.listCopiesInBranch()

            elif choice == "4":
                self.fancyTerminal.addCrumb("Register")
                self.fancyTerminal.bannerClear()
                self.registerBranch()

            elif choice == "5":
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self.editBranch()

            elif choice == "back":
                return

            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press 'Enter' to try again: ")
                self.fancyTerminal.bannerClear()

    def _printBranches(self) -> None:
            """Returns a list of all registered branches
            shows their ID, branch name as well as their adress."""
            try:
                branchlist: list[Branch] = self.logicWrapper.listBranches()
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                self.fancyTerminal.removeCrumb()
                return True

            print("List of all branches: \n")
            print(
                f"┌{"─"*10}┬{"─"*25}┬{"─"*31}┐\n"
                f"│ {"BRANCH ID": <9}│ {"BRANCH NAME": <24}│ {"BRANCH ADDRESS": <30}│"
                )
            print(f"├{"─"*10}┼{"─"*25}┼{"─"*31}┤")
            for branch in branchlist:
                 print(
                    f"│ {branch.branchID: <9}│ {branch.branchName: <24}"
                    f"│ {branch.branchAddress: <30}│"
                    )
            print(f"└{"─"*10}┴{"─"*25}┴{"─"*31}┘")

    def _branchEdit(self, branch: Branch) -> None:
        """Saves all the modifications on branch information.
        You are able to modify the branch name, adress and zip code."""
        inMotion = True
        while inMotion:
            print(
                f"Modifying branch with the ID {branch.branchID}:\n\n"
                f"[1] NAME: {branch.branchName} \n"
                f"[2] ADDRESS: {branch.branchAddress}\n"
                f"[3] ZIP CODE: {branch.branchZip} \n"
                )
            selection: str = self._prompt("Please Select What You Would Like to Modify [1-3]: ")
            if selection == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.addCrumb("info")
                self.fancyTerminal.bannerClear()
                return
            elif selection in ("1", "2", "3"):
                original = (branch.branchName, branch.branchAddress, branch.branchZip)
                if selection == "1":
                    change: str = self._prompt("Please enter new name: ")
                    branch.branchName = change
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                elif selection == "2":
                    change: str = self._prompt("Please enter new Address: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    branch.branchAddress = change
                else:
                    change: str = self._prompt("Please enter new Zip Code: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    branch.branchZip = change

                try:
                    self.logicWrapper.editBranch(branch)
                except NotFoundError as error:
                    branch.branchName, branch.branchAddress, branch.branchZip = original
                    self.fancyTerminal.resetAfterError(error)
                    self._prompt("Press 'Enter' to continue: ")
                    self.fancyTerminal.bannerClear()
                    continue
                self.fancyTerminal.bannerClear()
                print("Information Successfully Updated!\n")
                self._prompt("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()
            else:
                self.fancyTerminal.bannerClear()
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()

    def listBranches(self) -> None:
        """Lists all branches.
        Shows their ID, name and address as well as a modification prompt."""
        self.fancyTerminal.bannerClear()
        self._printBranches()
        input("\nPress 'Enter' to go back: ")
        self.fancyTerminal.removeCrumb()
        return

    def infoBranch(self) -> None:
        """Get information about a specific branch."""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBranches()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            branchID: str = self._prompt("\nPlease enter branch ID for more information: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                return
            try:
                branchInfo: Branch = self.logicWrapper.infoBranch(branchID)
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                self._prompt("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()
                continue
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                self._prompt("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()
                continue
            self.fancyTerminal.bannerClear()
            print(
                f"Information for {branchInfo.branchName} \n\n"
                f"┌{"─"*20}┬{"─"*47}┐\n"
                f"│ {"ID:": <19}│ {branchInfo.branchID: <46}│\n"
                f"│ {"NAME:": <19}│ {branchInfo.branchName: <46}│\n"
                f"│ {"ADDRESS:": <19}│ {branchInfo.branchAddress: <46}│\n"
                f"│ {"ZIP CODE:": <19}│ {branchInfo.branchZip: <46}│\n"
                f"└{"─"*20}┴{"─"*47}┘"
                )
            print()
            choice = self._prompt("Do you want to edit the branch? y/n: ")
            if choice == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            elif choice.lower() == "y":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self._branchEdit(branchInfo)
            elif choice.lower() == "n":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press 'Enter' to try again: ")
                self.fancyTerminal.bannerClear()
                continue

    def listCopiesInBranch(self) -> None:
        """List of all physical copies at a particular branch.
        Displays a spesific physical copies id, title and their status,
        wether they are available or not."""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBranches()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            branchID: str = self._prompt("\nPlease enter branch ID: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                return
            try:
                branch: Branch = self.logicWrapper.infoBranch(branchID)
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                continue
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                continue
            branchCopies: list[PhysicalCopy] = self.logicWrapper.listCopiesInBranch(branchID)
            if not branchCopies:
                self.fancyTerminal.resetAfterError("Branch does not have physical copies yet\n")
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                continue
            else:
                self.fancyTerminal.bannerClear()
                print(
                    f"All physical copies at: {branch.branchName}\n\n"
                    f"┌{"─"*10}┬{"─"*45}┬{"─"*11}┐\n"
                    f"│ {"COPY ID": <9}│ {"TITLE": <44}│ {"STATUS": <10}│\n"
                    f"├{"─"*10}┼{"─"*45}┼{"─"*11}┤"
                    )
                for copy in branchCopies:
                    print(f"│ {copy.copyID:<9}│ {copy.copyTitle:<44}│ {copy.copyStatus:<10}│")
                print(f"└{"─"*10}┴{"─"*45}┴{"─"*11}┘")
                print()
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                continue

    def registerBranch(self) -> None:
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        inMotion = True
        while inMotion:
            try:
                self.logicWrapper.infoBranch("1")
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            print("Register a new branch: ")
            branchName = self._prompt("Name of branch: ")
            if branchName == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            branchAddress = self._prompt("Address of branch: ")
            if branchAddress == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            branchZip = self._prompt("Branch zip code: ")
            if branchZip == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            branch: Branch = Branch(branchName = branchName,
                                    branchAddress = branchAddress,
                                    branchZip = branchZip)
            try:
                newBranch: Branch = self.logicWrapper.registerBranch(branch)
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
            if newBranch.branchID is not None:
                self.fancyTerminal.bannerClear()
                print(f"{newBranch.branchName} successfully added!\n")
                print(
                    f"┌{"─"*18}┬{"─"*49}┐\n"
                    f"│ {"ID:": <17}│ {newBranch.branchID: <48}│\n"
                    f"│ {"NAME:": <17}│ {newBranch.branchName: <48}│\n"
                    f"│ {"ADDRESS:": <17}│ {newBranch.branchAddress: <48}│\n"
                    f"│ {"ZIP CODE:": <17}│ {newBranch.branchZip: <48}│\n"
                    f"└{"─"*18}┴{"─"*49}┘\n"
                    )
                print()
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            self.fancyTerminal.resetAfterError("Incorrect zip code format")

    def editBranch(self) -> None:
        """Modify branch info and saves the modifications."""
        inMotion = True
        while inMotion:
            print("Update info on an existing branch")
            checkIfMissing = self._printBranches()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            branchID: str = self._prompt("\nPlease enter branch ID to modify: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            try:
                branch: Branch = self.logicWrapper.infoBranch(branchID)
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                continue
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.bannerClear()
                continue
            self.fancyTerminal.bannerClear()
            self._branchEdit(branch)