#from logic.LogicWrapper import LogicWrapper as LogicWrapper_Type_hint #TA approved - for type hints only
from models.book import Book
from models.exceptions import LibraryError, NotFoundError
from typing import Callable

class BookUI:
    def __init__(self, _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper: LogicWrapper) -> None: #TA approved
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper #TA approved

    def menuBook(self) -> None:
        while True:
            self.fancyTerminal.bannerClear()
            print(
                "Books: \n\n"
                "[1] List all Books\n"
                "[2] View Info on Any Book\n"
                "[3] List all Copies of a Book\n"
                "[4] Add a New Book\n"
                "[5] Update Info on an Existing Book\n"
                "[6] Add a new Copy\n"
            )

            choice: str = self._prompt("Please choose an Action [1-5]: ")
            print()

            if choice == "1":
                self.fancyTerminal.addCrumb("List")
                self.fancyTerminal.bannerClear()
                self.listAllBooks()

            elif choice == "2":
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                self.infoBook()

            elif choice == "3":
                self.fancyTerminal.addCrumb("Copies")
                self.fancyTerminal.bannerClear()
                self.listBookCopies()

            elif choice == "4":
                self.fancyTerminal.addCrumb("Register")
                self.fancyTerminal.bannerClear()
                self.registerBook()

            elif choice == "5":
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self.editBook()

            elif choice == "6":
                bookID = int(input("Enter bookID:"))
                branchID = int(input("Enter branchID:"))
                print(self.logicWrapper.registerCopy(bookID, branchID))
                print("bíddu")

            elif choice == "back":
                return

            else:
                self.fancyTerminal.resetAfterError("Invalid input, please try again")


    def _printBooks(self) -> None:
            try:
                booklist: list[Book] = self.logicWrapper.listBook()
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                self.fancyTerminal.removeCrumb()
                return True


            print("List of all books: \n")
            print(
                f"┌{"─"*10}┬{"─"*25}┬{"─"*31}┐\n"
                f"│ {"Branch ID": <9}│ {"Branch name": <24}│ {"Branch address": <30}│"
                )
            print(f"├{"─"*10}┼{"─"*25}┼{"─"*31}┤")
            for book in booklist:
                print(f"│ {book.bookID: <9}│ {book.bookTitle: <24}│ {book.bookISBN: <30}│{book.bookAuthor: <30}{book.bookCategory: <30}{book.bookYear: <30}          ")
            print(f"└{"─"*10}┴{"─"*25}┴{"─"*31}┘")

    def _bookEdit(self, branch: Branch) -> None:
        inMotion = True
        while inMotion:
            print(
                f"Modifying branch with the ID {branch.bookID}:\n\n"
                f"[1] Name: {branch.bookTitle} \n"
                f"[2] ISBN: {branch.bookISBN}\n"
                f"[3] Author: {branch.bookAuthor} \n"
                f"[4] Category: {branch.bookCategory} \n"
                f"[5] Year: {branch.bookYear} \n"
                )
            selection: str = self._prompt("Please Select What You Would Like to Modify [1-5]: ")
            if selection == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            elif selection in ("1", "2", "3", "4", "5"):
                original = (branch.bookTitle, branch.bookISBN, branch.bookAuthor, branch.bookCategory, branch.bookYear)
                if selection == "1":
                    change: str = self._prompt("Please enter new Title: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        return
                    branch.bookTitle = change
                elif selection == "2":
                    change: str = self._prompt("Please enter new ISBN: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        return
                    branch.bookISBN = change
                elif selection == "3":
                    change: str = self._prompt("Please enter new Author: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        return
                    branch.bookAuthor = change
                elif selection == "4":
                    change: str = self._prompt("Please enter new Category: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        return
                    branch.bookCategory = change
                else:
                    change: str = self._prompt("Please enter new Year: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        return
                    branch.bookYear = change
                try:
                    editedBranch: Book = self.logicWrapper.editBook(branch)
                except NotFoundError as error:
                    branch.bookTitle, branch.bookISBN, branch.bookAuthor, branch.bookCategory, branch.bookYear = original
                    self.fancyTerminal.resetAfterError(error)
                    continue
                editedBranch: Branch = self.logicWrapper.editBook(branch)
                self.fancyTerminal.bannerClear()
                print(f"Information Successfully Updated!")
                print()
            else:
                self.fancyTerminal.bannerClear()
                print("Wrong input, try again")
                print()


    def listAllBooks(self) -> None:
        """Lists all books.
        Shows their ID, category and year as well as a modification prompt"""
        self.fancyTerminal.bannerClear()
        self._printBooks()
        input("Press 'Enter' to go back: ")
        self.fancyTerminal.removeCrumb()
        return


    def infoBook(self) -> None:
        """Get information about a specific branch"""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            branchID: str = self._prompt("Please enter branch ID for more information: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                return
            
            if branchID.isdigit():
                try:
                    branch_info: Book = self.logicWrapper.infoBook(int(branchID))
                except NotFoundError as error:
                    self.fancyTerminal.resetAfterError(error)
                    continue
                self.fancyTerminal.bannerClear()
                print(
                    f"Information for {branch_info.bookTitle} \n\n"
                    f"┌{"─"*20}┬{"─"*47}┐\n"
                    f"│ {"ID:": <19}│ {branch_info.bookID: <46}│\n"
                    f"│ {"Name:": <19}│ {branch_info.bookTitle: <46}│\n"
                    f"│ {"Author:": <19}│ {branch_info.bookAuthor: <46}│\n"
                    f"│ {"Zip code:": <19}│ {branch_info.bookISBN: <46}{branch_info.bookCategory: <30}{branch_info.bookYear: <30}│\n"
                    f"└{"─"*20}┴{"─"*47}┘\n"
                    )
                print()
                choice = self._prompt("Do you want to edit branch? y/n ")
                if choice.lower() == "y":
                    self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.addCrumb("Edit")
                    self.fancyTerminal.bannerClear()
                    self._bookEdit(branch_info)
                else:
                    self.fancyTerminal.removeCrumb()
                    return
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
            


    def listBookCopies(self) -> None:
        """list of all physical copies of a particular book"""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            bookID: str= self._prompt("Please enter book ID: ")
            if bookID == "back":
                self.fancyTerminal.removeCrumb()
                return
            if bookID.isdigit():
                try:
                    book: Book = self.logicWrapper.infoBook(bookID)
                except NotFoundError as error:
                    self.fancyTerminal.resetAfterError(error)
                    self.listBookCopies()
                bookCopies: list[int] = self.logicWrapper.listBookCopies(bookID)
                if not bookCopies:
                    self.fancyTerminal.resetAfterError("Book does not have physical copies yet")
                    input("Press 'Enter' to go back to the book menu: ")
                    self.fancyTerminal.removeCrumb()
                    continue
                else:
                    self.fancyTerminal.bannerClear()
                    print(
                        f"All physical copies of: {book.bookTitle}\n\n"
                        f"┌{"─"*10}┬{"─"*45}┬{"─"*11}┐\n"
                        f"│ {"Copy ID": <9}│ {"Title": <44}│ {"Status": <10}│\n"
                        f"├{"─"*10}┼{"─"*45}┼{"─"*11}┤"
                        )
                    for copy in bookCopies:
                        print(copy)
                    print(f"└{"─"*10}┴{"─"*45}┴{"─"*11}┘\n")
                    print()
                    input("Press 'Enter' to go back: ")
                    self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")


    def registerBook(self) -> None:
        """Create a new branch.
        Gets information about the new branch and sends it to the wrapper."""
        inMotion = True
        while inMotion:
            try:
                self.logicWrapper.infoBook(1)
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            print("Add a new branch: ")
            bookTitle = self._prompt("Book title: ")
            if bookTitle == "back":
                self.fancyTerminal.removeCrumb()
                return
            bookYear = self._prompt("Book Year: ")
            if bookYear == "back":
                self.fancyTerminal.removeCrumb()
                return
            bookISBN = self._prompt("Book ISBN: ")
            if bookISBN == "back":
                self.fancyTerminal.removeCrumb()
                return
            bookCategory = self._prompt("Book Category: ")
            if bookCategory == "back":
                self.fancyTerminal.removeCrumb()
                return
            bookAuthor = self._prompt("Book Author: ")
            if bookAuthor == "back":
                self.fancyTerminal.removeCrumb()
                return
            branch: Book = Book(bookTitle = bookTitle,
                                bookYear = bookYear,
                                bookISBN = bookISBN,
                                bookCategory = bookCategory,
                                bookAuthor = bookAuthor)
            try:
                bookInfo: Book = self.logicWrapper.registerBook(branch)
            except FileNotFoundError as error: # does this work as intended?
                self.fancyTerminal.resetAfterError(error)
            if bookInfo.bookID is not None:
                self.fancyTerminal.bannerClear()
                print(f"{bookInfo.bookTitle} successfully added!\n")
                print(
                     f"┌{"─"*20}┬{"─"*47}┐\n"
                    f"│ {"ID:": <19}│ {bookInfo.bookID: <46}│\n"
                    f"│ {"Name:": <19}│ {bookInfo.bookTitle: <46}│\n"
                    f"│ {"Author:": <19}│ {bookInfo.bookAuthor: <46}│\n"
                    f"│ {"Zip code:": <19}│ {bookInfo.bookISBN: <46}{bookInfo.bookCategory: <30}{bookInfo.bookYear: <30}│\n"
                    f"└{"─"*20}┴{"─"*47}┘\n"
                    )
                print()
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            self.fancyTerminal.resetAfterError("Incorrect zip code format")
            


    def editBook(self) -> None:
        """Modify branch info"""
        inMotion = True
        while inMotion:
            print("Update info on an existing branch")
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            branchID: str = self._prompt("Please enter branch ID to modify: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                return
            if branchID.isdigit():
                try:
                    branch: Book = self.logicWrapper.infoBook(int(branchID))
                except NotFoundError as error:
                    self.fancyTerminal.resetAfterError(error)
                    input("Press 'Enter' to go back: ")
                    self.fancyTerminal.removeCrumb()
                    continue
                self.fancyTerminal.bannerClear()
                self._bookEdit(branch)
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                continue