from typing import Callable, TYPE_CHECKING
from models.book import Book
from models.physicalCopy import PhysicalCopy
from models.exceptions import NotFoundError, AlreadyExistsError

from ui.BranchUI import BranchUI

if TYPE_CHECKING:
    from ui.Terminal import FancyTerminal
    from logic.LogicWrapper import LogicWrapper

class BookUI:
    """Displays the user's book-related options in the system, such as 
    registering a book, removing a book and viewing information related to them"""

    def __init__(
        self, _prompt: Callable,
        menuMainMenu: Callable,
        fancyTerminal: FancyTerminal,
        logicWrapper: LogicWrapper
        ) -> None:
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal: FancyTerminal = fancyTerminal
        self.logicWrapper: LogicWrapper = logicWrapper

        self.branchUI: BranchUI = BranchUI


    def menuBook(self) -> None:
        """Shows the book menu and handles the selected action."""
        while True:
            self.fancyTerminal.bannerClear()
            print(
                "Books: \n\n"
                "[1] List all Books\n"
                "[2] View Info on Any Book\n"
                "[3] List all Copies of a Book\n"
                "[4] Register a new Book\n"
                "[5] Update Info on an Existing Book\n"
                "[6] Register a new Copy\n"
            )

            choice: str = self._prompt("Please choose an Action [1-6]: ")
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
                self.fancyTerminal.addCrumb("Register Book")
                self.fancyTerminal.bannerClear()
                self.registerBook()

            elif choice == "5":
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self.editBook()

            elif choice == "6":
                self.fancyTerminal.addCrumb("Register Copy")
                self.fancyTerminal.bannerClear()
                self.registerCopy()

            elif choice == "back":
                return

            else:
                self.fancyTerminal.resetAfterError("Invalid input, please try again")
                input("Press 'Enter' to try again: ")
                self.fancyTerminal.bannerClear()

    def _printBooks(self) -> None:
            """Prints a list of all books in system"""
            try:
                booklist: list[Book] = self.logicWrapper.listBook()
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                self.fancyTerminal.removeCrumb()
                return True


            print("List of all books: \n")
            print(
                f"┌{"─"*9}┬{"─"*46}┬{"─"*9}┬{"─"*26}┐\n"
                f"│ {"BOOK ID": <8}│ {"TITLE": <45}│ {"YEAR": <8}│ {"AUTHOR": <25}│"
                )
            print(f"├{"─"*9}┼{"─"*46}┼{"─"*9}┼{"─"*26}┤")
            for book in booklist:
                print(f"│ {book.bookID: <8}│ {book.bookTitle: <45}│"
                f" {book.bookYear: <7} │ {book.bookAuthor: <25}│")
            print(f"└{"─"*9}┴{"─"*46}┴{"─"*9}┴{"─"*26}┘")


    def _bookEdit(self, book: Book) -> None:
        """Lets the user edit and save a book's details."""
        inMotion = True
        while inMotion:
            print(
                f"Modifying book with the ID {book.bookID}:\n\n"
                f"[1] NAME: {book.bookTitle} \n"
                f"[2] ISBN: {book.bookISBN}\n"
                f"[3] AUTHOR: {book.bookAuthor} \n"
                f"[4] CATEGORY: {book.bookCategory} \n"
                f"[5] YEAR: {book.bookYear} \n"
                )
            selection: str = self._prompt("Please Select What You Would Like to Modify [1-5]: ")
            if selection == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.addCrumb("Info")
                self.fancyTerminal.bannerClear()
                return
            elif selection in ("1", "2", "3", "4", "5"):
                original = (book.bookTitle, book.bookISBN,
                            book.bookAuthor, book.bookCategory, book.bookYear)
                if selection == "1":
                    change: str = self._prompt("Please enter new Title: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    book.bookTitle = change
                elif selection == "2":
                    change: str = self._prompt("Please enter new ISBN: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    book.bookISBN = change
                elif selection == "3":
                    change: str = self._prompt("Please enter new Author: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    book.bookAuthor = change
                elif selection == "4":
                    change: str = self._prompt("Please enter new Category: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    book.bookCategory = change
                else:
                    change: str = self._prompt("Please enter new Year: ")
                    if change == "back":
                        self.fancyTerminal.removeCrumb()
                        self.fancyTerminal.addCrumb("info")
                        self.fancyTerminal.bannerClear()
                        return
                    book.bookYear = change
                try:
                    self.logicWrapper.editBook(book)
                except NotFoundError as error:
                    (book.bookTitle, book.bookISBN, book.bookAuthor,
                    book.bookCategory, book.bookYear) = original
                    self.fancyTerminal.resetAfterError(error)
                    self._prompt("Press 'Enter' to continue: ")
                    self.fancyTerminal.bannerClear()
                    continue
                self.fancyTerminal.bannerClear()
                print("Information Successfully Updated!\n")
                input("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()
            else:
                self.fancyTerminal.bannerClear()
                print("Wrong input, try again")
                input("Press 'Enter' to continue: ")
                self.fancyTerminal.bannerClear()


    def listAllBooks(self) -> None:
        """Lists all books.
        Shows their ID, category and year as well as a modification prompt."""
        self.fancyTerminal.bannerClear()
        self._printBooks()
        input("\nPress 'Enter' to go back: ")
        self.fancyTerminal.removeCrumb()
        return


    def infoBook(self) -> None:
        """Get information about a specific book"""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            bookID: str = self._prompt("\nPlease enter book ID for more information: ")
            if bookID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            try:
                bookInfo: Book = self.logicWrapper.infoBook(bookID)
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
                f"Information for {bookInfo.bookTitle} \n\n"
                f"┌{"─"*20}┬{"─"*47}┐\n"
                f"│ {"ID:": <19}│ {bookInfo.bookID: <46}│\n"
                f"│ {"TITLE:": <19}│ {bookInfo.bookTitle: <46}│\n"
                f"│ {"YEAR:": <19}│ {bookInfo.bookYear: <46}│\n"
                f"│ {"AUTHOR:": <19}│ {bookInfo.bookAuthor: <46}│\n"
                f"│ {"CATEGORY:": <19}│ {bookInfo.bookCategory: <46}│\n"
                f"│ {"ISBN:": <19}│ {bookInfo.bookISBN: <46}│\n"
                f"└{"─"*20}┴{"─"*47}┘"
                )
            print()
            choice = self._prompt("Do you want to edit the book? y/n ")
            if choice == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            elif choice.lower() == "y":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.addCrumb("Edit")
                self.fancyTerminal.bannerClear()
                self._bookEdit(bookInfo)
            elif choice.lower() == "n":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.addCrumb("Info")
                return
            else:
                self.fancyTerminal.resetAfterError("Wrong input, try again")
                input("Press 'Enter' to try again: ")
                self.fancyTerminal.bannerClear()
                continue


    def listBookCopies(self) -> None:
        """list of all physical copies from a particular book"""
        inMotion = True
        while inMotion:
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            bookID: str = self._prompt("\nPlease enter book ID: ")
            if bookID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            try:
                book: Book = self.logicWrapper.infoBook(bookID)
            except NotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.listBookCopies()
            except ValueError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                continue
            bookCopies: list[PhysicalCopy] = self.logicWrapper.listBookCopies(bookID)
            if not bookCopies:
                self.fancyTerminal.resetAfterError("This book does not have physical copies yet")
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                continue
            else:
                self.fancyTerminal.bannerClear()
                print(
                    f"All physical copies for {book.bookTitle}\n\n"
                    f"┌{"─"*10}┬{"─"*11}┐\n"
                    f"│ {"COPY ID": <9}│ {"STATUS": <10}│\n"
                    f"├{"─"*10}┼{"─"*11}┤"
                    )
                for copy in bookCopies:
                    print(f"│ {copy.copyID:<9}│ {copy.copyStatus:<10}│")
                print(f"└{"─"*10}┴{"─"*11}┘")
                print()
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                continue


    def registerBook(self) -> None:
        """Create a new book.
        Gets information about the new book and sends it to the wrapper.
        """
        inMotion = True
        while inMotion:
            try:
                self.logicWrapper.infoBook(1)
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            print("Register a new book: ")
            bookTitle = self._prompt("Book title: ")
            if bookTitle == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            bookYear = self._prompt("Book Year: ")
            if bookYear == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            bookISBN = self._prompt("Book ISBN: ")
            if bookISBN == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            bookCategory = self._prompt("Book Category: ")
            if bookCategory == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            bookAuthor = self._prompt("Book Author: ")
            if bookAuthor == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            book: Book = Book(bookTitle = bookTitle,
                                bookYear = bookYear,
                                bookISBN = bookISBN,
                                bookCategory = bookCategory,
                                bookAuthor = bookAuthor)
            try:
                bookInfo: Book = self.logicWrapper.registerBook(book)
                self.fancyTerminal.bannerClear()
                print(f"{bookInfo.bookTitle} successfully added!\n")
                print(
                    f"Information for {bookInfo.bookTitle} \n\n"
                    f"┌{"─"*20}┬{"─"*47}┐\n"
                    f"│ {"ID:": <19}│ {bookInfo.bookID: <46}│\n"
                    f"│ {"TITLE:": <19}│ {bookInfo.bookTitle: <46}│\n"
                    f"│ {"YEAR:": <19}│ {bookInfo.bookYear: <46}│\n"
                    f"│ {"AUTHOR:": <19}│ {bookInfo.bookAuthor: <46}│\n"
                    f"│ {"CATEGORY:": <19}│ {bookInfo.bookCategory: <46}│\n"
                    f"│ {"ISBN:": <19}│ {bookInfo.bookISBN: <46}│\n"
                    f"└{"─"*20}┴{"─"*47}┘\n"
                    )
                print()
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            except FileNotFoundError as error:
                self.fancyTerminal.resetAfterError(error)
            except AlreadyExistsError as error:
                self.fancyTerminal.resetAfterError(error)




    def editBook(self) -> None:
        """Modify book info"""
        inMotion = True
        while inMotion:
            print("Update info on an existing book")
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            bookID: str = self._prompt("\nPlease enter book ID to modify: ")
            if bookID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            try:
                book: Book = self.logicWrapper.infoBook(bookID)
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
            self._bookEdit(book)


    def registerCopy(self) -> None:
        """Create a new book copy.
        Gets information about the new copy and sends it to the wrapper.
        """
        inMotion = True
        while inMotion:
            print("Register a new book copy: ")
            checkIfMissing = self._printBooks()
            if checkIfMissing:
                input("Press 'Enter' to go back: ")
                self.fancyTerminal.removeCrumb()
                return
            bookID = self._prompt("\nEnter bookID: ")
            if bookID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            self.fancyTerminal.bannerClear()
            self.branchUI._printBranches(self)
            branchID = self._prompt("Enter branchID: ")
            if branchID == "back":
                self.fancyTerminal.removeCrumb()
                self.fancyTerminal.bannerClear()
                return
            newCopy = self.logicWrapper.registerCopy(bookID, branchID)


            print(f"A new copy of {newCopy.copyTitle} has been registered")
            input("Press 'Enter' to go back: ")
