from models.exceptions import LibraryError, NotFoundError, QuitInput
from models.book import Book
from ui.Terminal import FancyTerminal
from models.category import Category
from models.author import Author
from collections.abc import Callable


class BookUI:
    def __init__(
        self,
        _prompt: Callable,
        menuMainMenu: Callable,
        fancyTerminal: FancyTerminal,
        logicWrapper,
    ):
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper

    def menuBook(self) -> None:
        self.fancyTerminal.bannerClear()
        while True:

            print(
                "Book:\n\n"
                "[1] Register New Book\n"
                "[2] List of all Books\n"
                "[3] Search for a Book\n"
                "[4] Modify Book Information\n"
                "[5] Register New Physical-Copy\n"
                "[6] View Physical Copies of a Book\n"
                "[7] Register New Author\n"
                "[8] Modify a Author\n"
                "[9] Register New Catagory\n"
                "[10] Modify a Catagory\n"
            )

            try:
                choice: str = self._prompt("Please choose an action [1-10]: ")
                print()

                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.registerNewBook()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.listAllBooks()
                    while True:
                        destination = self._prompt(
                            "\n[B] Back to Book Menu | [M] Main Menu: "
                        ).casefold()

                        if destination in ("b", "m"):
                            break

                        print("Invalid choice. Please enter B or M.")

                    if destination == "m":
                        self.menuMainMenu()
                        return

                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "3":
                    self.fancyTerminal.bannerClear()
                    self.searchForBook()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "4":
                    while True:
                        self.fancyTerminal.bannerClear()
                        if self.modifyBook() is False:
                            break

                        while True:
                            nextChoice = self._prompt(
                                "\n[Y] Modify another book | [B] Back to Book Menu: "
                            ).lower()

                            if nextChoice in ("y", "b"):
                                break

                            print("Please enter Y or B.")

                        if nextChoice == "b":
                            break

                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "5":
                    self.fancyTerminal.bannerClear()
                    self.registerNewPhysicalCopy()
                    break

                elif choice == "6":
                    self.fancyTerminal.bannerClear()
                    self.viewPhysicalCopiesofBook()
                    break

                elif choice == "7":
                    self.fancyTerminal.bannerClear()
                    self.registerNewAuthor()
                    break

                elif choice == "8":
                    self.fancyTerminal.bannerClear()
                    self.modifyAuthor()
                    break

                elif choice == "9":
                    self.fancyTerminal.bannerClear()
                    self.registerNewCategory()
                    break

                elif choice == "10":
                    self.fancyTerminal.bannerClear()
                    self.modifyCategory()
                    break

                else:
                    self.fancyTerminal.resetAfterError(
                        "Invalid input. Please choose a number from 1 to 10."
                    )

            except QuitInput:
                self.menuMainMenu()

    def registerNewBook(self):
        """Register a new book.
        Gets information about the new book and sends it to the wrapper.
        """
        try:
            while True:
                print("Register New Book:\n")

                bookTitle = self._prompt("Enter Book Title: ")
                bookISBN = self._prompt("Enter ISBN: ")
                if not bookISBN.isdigit():
                    self.fancyTerminal.resetAfterError(
                        "Please enter an ISBN using digits only."
                    )
                    continue
                try:
                    authorID = int(self._prompt("Enter Author ID: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError(
                        "Please enter a number for Author ID."
                    )
                    continue
                except QuitInput:
                    self.menuBook()

                author = self.logicWrapper.findAuthorByID(authorID)
                if author is None:
                    self.fancyTerminal.resetAfterError("Author not found.")
                    continue

                bookAuthor = author.authorName

                try:
                    bookCategory = self._prompt("Enter Category: ")
                    bookPublicationYear = int(self._prompt("Enter Publication Year: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError(
                        "Please enter a valid publication year."
                    )
                    continue
                except QuitInput:
                    self.menuBook()

                confirmation = (
                    input("Do You Want To Register This Book? (Y/N): ").strip().lower()
                )
                if confirmation != "y":
                    return

                book: Book = Book(
                    bookName=bookTitle,
                    bookYear=bookPublicationYear,
                    bookAuthor=bookAuthor,
                    authorID=authorID,
                    bookISBN=bookISBN,
                    bookCategory=bookCategory,
                )

                try:
                    savedBook = self.logicWrapper.registerBook(book)
                except ValueError as error:
                    self.fancyTerminal.resetAfterError(str(error))
                    input("Press Enter to go back: ")
                    return

                print("\nBook Registered Successfully!\n")  ## needs to be tested
                print(f"Book ID: {savedBook.bookID}")
                print(f"Title: {bookTitle}")
                print(f"Author: {bookAuthor}")
                print(f"Publication Year: {bookPublicationYear}")
                print(f"Category: {bookCategory}")
                print(f"ISBN: {bookISBN}")

                while True:
                    choice = self._prompt(
                        "\n[Y] Register another book | [B] Back to Book Menu: "
                    ).lower()

                    if choice == "y":
                        self.fancyTerminal.bannerClear()
                        break

                    if choice == "b":
                        return

                    print("Please enter Y or B.")
        except QuitInput:
            return

    def listAllBooks(self):  ## needs to be tested when ready
        """Staff can see lists of all registered books,
        they can see the book ID, book category, the year it was published and the books category
        """

        books = self.logicWrapper.listBook()
        if not books:
            print("No books registered.")
            return

        print(
            "List of all Books:\n"
        )  ## i think we should skip this step, wayyy too many books and too much data on the screen
        print("ID | Title | Author | Year | Category | ISBN")

        for book in books:
            print(
                f"{book.bookID} | {book.bookName} | {book.bookAuthor} | "
                f"{book.bookYear} | {book.bookCategory} | {book.bookISBN}"
            )

    def searchForBook(self):
        books = self.logicWrapper.listBook()
        if not books:
            print("No books registered.")
            return

        while True:
            print("Search for a Book: ")  ## needs to be tested
            print(
                "Book:\n"
                "[1] Search by ID:\n"
                "[2] Search by Title:\n"
                "[3] Search by Author: \n"
                "[4] Search by Category:\n"
                "[5] Search by ISBN:\n"
            )
            try:
                choice = self._prompt("Please choose an action [1-5]: ")
            except QuitInput:
                self.menuBook()
                return

            if choice in ["1", "2", "3", "4", "5"]:
                break

            self.fancyTerminal.resetAfterError(
                "Invalid choice. Please choose a number from 1 to 5."
            )

        if choice == "1":
            while True:
                try:
                    search = self._prompt("Please enter book ID: ")
                except QuitInput:
                    self.menuBook()
                    return

                if not search.isdecimal():
                    print("Please enter a number for the Book ID.")
                    continue

                matchingBooks = [book for book in books if str(book.bookID) == search]
                if matchingBooks:
                    break

                print("No book found with that ID. Please try again.")

        elif choice == "2":
            while True:
                try:
                    search = (
                        self._prompt("Please enter book title: ").strip().casefold()
                    )
                except QuitInput:
                    self.menuBook()
                    return

                if not search:
                    print("Please enter a book title.")
                    continue

                matchingBooks = [
                    book for book in books if search in book.bookName.casefold()
                ]
                if matchingBooks:
                    break

                self.fancyTerminal.resetAfterError("No books found. Please try again.")
        elif choice == "3":
            try:
                search = self._prompt("Please enter book author: ").casefold()
            except QuitInput:
                self.menuBook()
                return
            matchingBooks = [
                book for book in books if search in str(book.bookAuthor).casefold()
            ]

        elif choice == "4":
            while True:
                try:
                    search = (
                        self._prompt("Please enter book category: ").strip().casefold()
                    )
                except QuitInput:
                    return

                matchingBooks = [
                    book
                    for book in books
                    if search and search in str(book.bookCategory).casefold()
                ]

                if matchingBooks:
                    break

                self.fancyTerminal.resetAfterError(
                    "No books found in that category. Please try again."
                )

        elif choice == "5":
            try:
                search = self._prompt("Please enter book ISBN")
            except QuitInput:
                self.menuBook()
                return
            matchingBooks = [book for book in books if str(book.bookISBN) == search]

        else:
            self.fancyTerminal.resetAfterError("Invalid choice: ")
            return

        if not search or not matchingBooks:
            self.fancyTerminal.resetAfterError("No books found.")
            return

        for book in matchingBooks:  ## needs to be tested
            print(f"\nBook ID: {book.bookID}")
            print(f"\n Title: {book.bookName}")
            print(f"\n ISBN: {book.bookISBN}")
            print(f"\n Author: {book.bookAuthor}")
            print(f"\n Category: {book.bookCategory}")
            print(f"\n Publication Year:{book.bookYear}")

        while True:
            choice = (
                input("Enter [E] to edit book information, or press Enter to go back: ")
                .strip()
                .casefold()
            )

            if choice in ("e", ""):
                break

            print("Invalid choice. Enter E to edit or press Enter to go back.")

        if choice == "e":
            if len(matchingBooks) == 1:
                self.modifyBook(book=matchingBooks[0])
            else:
                self.modifyBook(matchingBooks=matchingBooks)

    def modifyBook(self, book=None, matchingBooks=None):
        try:
            while book is None:
                try:
                    bookID = int(self._prompt("Enter Book ID: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError(
                        "Please enter a number for the Book ID."
                    )
                    continue

                if matchingBooks is None:
                    book = self.logicWrapper.infoBook(bookID)
                else:
                    book = next(
                        (result for result in matchingBooks if result.bookID == bookID),
                        None,
                    )

                if book is None:
                    self.fancyTerminal.resetAfterError(
                        "Book not found. Please try again."
                    )

            fields = {
                "1": ("Title", "bookName"),
                "2": ("ISBN", "bookISBN"),
                "3": ("Author", "bookAuthor"),
                "4": ("Category", "bookCategory"),
                "5": ("Publication year", "bookYear"),
            }

            while True:
                print(f"\nModify Book Information\nBook ID: {book.bookID}")
                for number, (label, field) in fields.items():
                    print(f"[{number}] {label}: {getattr(book, field)}")

                choice = self._prompt("Choose which information you want to modify: ")
                if choice in fields:
                    break

                self.fancyTerminal.resetAfterError(
                    "Invalid choice. Please choose a number from 1 to 5."
                )

            label, field = fields[choice]
            print(f"Current {label.lower()}: {getattr(book, field)}")
            newValue = self._prompt(f"Enter new {label.lower()}: ").strip()

            if not newValue:
                print("Please enter a value.")
                return

            if field == "bookISBN" and not newValue.isdecimal():
                print("Please enter an ISBN using digits only.")
                return

            if field == "bookYear":
                newValue = int(newValue)

            confirmation = self._prompt("Do you want to save the changes? (Y/N): ")
            if confirmation.casefold() != "y":
                print("Changes cancelled.")
                return

            updatedData = vars(book).copy()
            updatedData[field] = newValue
            updatedBook = Book(**updatedData)

        except QuitInput:
            return False
        except ValueError:
            print("Please enter a number for the Book ID or publication year.")
            return

        if self.logicWrapper.editBook(updatedBook):
            print("Book information updated successfully.")
        else:
            print("Could not update the book.")

    def registerNewPhysicalCopy(self):
        """Staff can register a new physical copy of a book"""
        print("Register New Physical Copy:\n")

        try:
            while True:
                try:
                    bookID = int(self._prompt("Enter Book ID: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError(
                        "Please enter a number for the Book ID."
                    )
                    continue

                book = self.logicWrapper.infoBook(bookID)
                if book is not None:
                    break

                self.fancyTerminal.resetAfterError("Book not found. Please try again.")

            while True:
                print(f"Title: {book.bookName}")
                branchID = self._prompt("Enter Branch ID: ")

                try:
                    copyID = self.logicWrapper.registerCopy(book, branchID)
                except NotFoundError:
                    self.fancyTerminal.resetAfterError(
                        "Branch not found. Please try again."
                    )
                    continue
                except OSError:
                    self.fancyTerminal.resetAfterError(
                        "Could not save the physical copy."
                    )
                    input("Press Enter to go back: ")
                    break

                self.fancyTerminal.bannerClear()
                print("Physical copy successfully added!\n")
                print(
                    f"| Copy ID:   | {copyID}\n"
                    f"| Book ID:   | {book.bookID}\n"
                    f"| Title:     | {book.bookName}\n"
                    f"| Branch ID: | {branchID}"
                )
                input("\nPress Enter to go back: ")
                break

        except QuitInput:
            pass

        self.menuBook()

    def viewPhysicalCopiesofBook(self):
        """Staff can view all physical copies of a book"""
        print("View Physical Copies of a Book:")

        while True:

            try:
                bookID = self._prompt("Enter Book ID: ")
            except QuitInput:
                self.menuBook()
                return

            if not bookID.isdecimal():
                print("Please enter a number for the Book ID.")
                continue

            bookID = int(bookID)
            selectedBook = self.logicWrapper.infoBook(bookID)

            if selectedBook is None:
                print("Book not found.")
                continue
            break

        print(f"Title: {selectedBook.bookName}")
        print(f"Author: {selectedBook.bookAuthor}")

        copies = self.logicWrapper.listBookCopies(bookID)
        if not copies:
            print("No physical copies found.")
            return

        print("\nCopy ID | Branch ID")
        for copy in copies:
            print(f"{copy.copyID} | {copy.copyLoc}")

    def registerNewAuthor(self):
        """"""  ## obvious
        print("Register New Author: \n")
        try:
            newAuthorName = self._prompt("Enter Authors name or pen name: ")
        except QuitInput:
            self.menuBook()
        if not newAuthorName:  ## what?
            self.fancyTerminal.resetAfterError("Please enter Authors name: ")
            self.registerNewAuthor()
        try:
            authorYear = int(self._prompt("Enter author's birth year: "))
        except ValueError:
            self.fancyTerminal.resetAfterError("Please enter a valid birth year. ")
            self.registerNewAuthor()
        except QuitInput:
            self.menuBook()

        author = Author(authorName=newAuthorName, authorYear=authorYear)
        savedAuthor = self.logicWrapper.registerAuthor(author)

        print(f"\n Author registered successfully!")  ## needs testing
        print(f"\n Author ID: {savedAuthor.authorID}")  ## also, what if file not found?

    def modifyAuthor(self):
        """Modify Author info"""

        print("Modify an Author:\n")
        try:
            authorIDModify = self._prompt("Enter the author’s ID: ")
        except QuitInput:
            self.menuBook()

        try:
            authorID = int(authorIDModify)
        except ValueError:
            print("Please enter a number for Author ID.")
            return

        selectedAuthor = self.logicWrapper.findAuthorByID(authorID)

        if selectedAuthor is None:
            print("Author not found, please enter a valdi author ID.")
            self.modifyAuthor()
            return

        print(f"Modifying Author with the ID {authorIDModify}:")
        print(f"Current author name: {selectedAuthor.authorName}")
        try:
            newAuthorName = input("Enter the updated name or pen name: ")
        except QuitInput:
            self.modifyAuthor()
        if not newAuthorName:  ## i dont understand :(
            self.fancyTerminal.resetAfterError("Please enter an author name. ")
            self.modifyAuthor()

        selectedAuthor.authorName = newAuthorName
        self.logicWrapper.editAuthor(selectedAuthor)
        print(
            "Author updated successfully!"
        )  # maybe print the new name and do a input(press anything to go back)?

    def registerNewCategory(self):
        """"""

        print("Register New Category:\n")
        try:
            newCategoryName = self._prompt("Enter category name: ")

        except QuitInput:
            self.menuBook()
            return

        if not newCategoryName:
            print("Please enter a category name.")
            return

        category = Category(categoryName=newCategoryName)
        savedCategory = self.logicWrapper.registerCategory(category)

        print(f"Category name: {savedCategory.categoryName}")
        input("Press Enter to continue...")

    def modifyCategory(self):
        """Modify Category Info"""

        print("Modify Category:\n")
        try:
            currentCategoryName = self._prompt("Enter the current category name: ")
        except QuitInput:
            self.menuBook()
        if not currentCategoryName:
            self.fancyTerminal.resetAfterError(
                "Please enter the current category name."
            )
            self.modifyCategory()

        categories = self.logicWrapper.listCategories()
        selectedCategory = None

        for category in categories:
            if (
                category.categoryName.casefold() == currentCategoryName.casefold()
            ):  ## dataprobably
                selectedCategory = category
                break

        if selectedCategory is None:
            self.fancyTerminal.resetAfterError("Category not found.")
            self.modifyCategory()

        print(f"\nCurrent category name: {selectedCategory.categoryName}")
        try:
            newCategoryName = input("Enter a new category name: ").strip()
        except QuitInput:
            self.modifyCategory()

        if not newCategoryName:
            self.fancyTerminal.resetAfterError("Please enter a new category name.")
            self.modifyCategory()

        if self.logicWrapper.editCategory(
            currentCategoryName, newCategoryName
        ):  ## does this return true or false?
            print("Category updated successfully.")  ## wont see this
        else:
            print("Could not update the category.")  ## or this
        input("Press Enter to continue...")
