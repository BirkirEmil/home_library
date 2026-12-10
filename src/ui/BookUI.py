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
                    self.fancyTerminal.addCrumb("Register")
                    self.fancyTerminal.bannerClear()
                    try:
                        self.registerNewBook()
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "2":
                    self.fancyTerminal.addCrumb("List")
                    self.fancyTerminal.bannerClear()
                    try:
                        self.listAllBooks()
                        input("Press 'Enter' to go back: ")
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "3":
                    self.fancyTerminal.addCrumb("Search")
                    self.fancyTerminal.bannerClear()
                    try:
                        self.searchForBook()
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "4":
                    self.fancyTerminal.addCrumb("Edit")
                    self.fancyTerminal.bannerClear()
                    try:
                        if self.modifyBook():
                            input("Press 'Enter' to go back: ")
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "5":
                    self.fancyTerminal.addCrumb("Register Copy")
                    self.fancyTerminal.bannerClear()
                    try:
                        self.registerNewPhysicalCopy()
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "6":
                    self.fancyTerminal.addCrumb("Copies")
                    self.fancyTerminal.bannerClear()
                    try:
                        self.viewPhysicalCopiesofBook()
                    finally:
                        self.fancyTerminal.removeCrumb()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "7":
                    self.fancyTerminal.bannerClear()
                    self.registerNewAuthor()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "8":
                    self.fancyTerminal.bannerClear()
                    self.modifyAuthor()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "9":
                    self.fancyTerminal.bannerClear()
                    self.registerNewCategory()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "10":
                    self.fancyTerminal.bannerClear()
                    self.modifyCategory()
                    self.fancyTerminal.bannerClear()
                    continue

                elif choice == "back":
                    return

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
                if bookTitle == "back":
                    return

                bookISBN = self._prompt("Enter ISBN: ")
                if bookISBN == "back":
                    return
                if not bookISBN.isdigit():
                    self.fancyTerminal.resetAfterError(
                        "Please enter an ISBN using digits only."
                    )
                    continue

                while True:
                    authorName = self._prompt(
                        "Enter author's name or pen name: "
                    ).strip()

                    if not authorName:
                        print("Please enter an author name.")
                        continue

                    matchingAuthors = [
                        author
                        for author in self.logicWrapper.listAuthors()
                        if author.authorName.strip().casefold() == authorName.casefold()
                    ]

                    if matchingAuthors:
                        author = matchingAuthors[0]

                        if len(matchingAuthors) > 1:
                            for match in matchingAuthors:
                                print(
                                    f"ID: {match.authorID} | Birth year: {match.authorYear}"
                                )

                            selectedID = self._prompt("Enter Author ID: ").strip()
                            author = next(
                                (
                                    match
                                    for match in matchingAuthors
                                    if str(match.authorID) == selectedID
                                ),
                                None,
                            )
                            if author is None:
                                print("Please choose an ID from the list.")
                                continue

                        break

                    while True:
                        choice = (
                            self._prompt(
                                f"Author '{authorName}' not found. Register this author? [Y/N]: "
                            )
                            .strip()
                            .lower()
                        )
                        if choice in ("y", "n"):
                            break
                        print("Please enter Y or N.")

                    if choice == "n":
                        continue

                    while True:
                        try:
                            authorYear = int(
                                self._prompt("Enter author's birth year: ")
                            )
                            break
                        except ValueError:
                            print("Please enter a valid birth year.")

                    author = self.logicWrapper.registerAuthor(
                        Author(authorName=authorName, authorYear=authorYear)
                    )
                    print(
                        f"Author registered successfully! Author ID: {author.authorID}"
                    )
                    break

                authorID = author.authorID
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
                    bookTitle=bookTitle,
                    bookYear=bookPublicationYear,
                    bookAuthor=bookAuthor,
                    AuthorID=authorID,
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
                        "\n[R] Register another book | [B] Back to Book Menu: "
                    ).lower()

                    if choice == "r":
                        self.fancyTerminal.bannerClear()
                        break

                    if choice == "b":
                        return

                    print("Please enter R or B.")
        except QuitInput:
            return

    def listAllBooks(self):  ## needs to be tested when ready
        """Display all registered books in a table."""
        books = self.logicWrapper.listBook()
        if not books:
            self.fancyTerminal.resetAfterError("No books registered.")
            return

        headers = ("ID", "Title", "Author", "Year", "Category", "ISBN")
        rows = [
            (
                str(book.bookID),
                str(book.bookName),
                str(book.bookAuthor),
                str(book.bookYear),
                str(book.bookCategory),
                str(book.bookISBN),
            )
            for book in books
        ]
        widths = [max(len(value) for value in column) for column in zip(headers, *rows)]
        borders = ["─" * (width + 2) for width in widths]

        print("List of all books:\n")
        print("┌" + "┬".join(borders) + "┐")
        print(
            "│"
            + "│".join(
                f" {heading:<{width}} " for heading, width in zip(headers, widths)
            )
            + "│"
        )
        print("├" + "┼".join(borders) + "┤")

        for row in rows:
            print(
                "│"
                + "│".join(f" {value:<{width}} " for value, width in zip(row, widths))
                + "│"
            )

        print("└" + "┴".join(borders) + "┘")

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

            if choice == "back":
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
                    self.fancyTerminal.resetAfterError(
                        "Please enter a number for the Book ID."
                    )
                    continue

                matchingBooks = [book for book in books if str(book.bookID) == search]
                if matchingBooks:
                    break

                self.fancyTerminal.resetAfterError(
                    "No book found with that ID. Please try again."
                )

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
                    self.fancyTerminal.resetAfterError("Please enter a book title.")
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

        self.fancyTerminal.bannerClear()

        for book in matchingBooks:
            details = [
                ("Book ID", book.bookID),
                ("Title", book.bookName),
                ("ISBN", book.bookISBN),
                ("Author", book.bookAuthor),
                ("Category", book.bookCategory),
                ("Publication year", book.bookYear),
            ]
            labelWidth = max(len(label) for label, _ in details)
            valueWidth = max(len(str(value)) for _, value in details)

            left = "─" * (labelWidth + 2)
            right = "─" * (valueWidth + 2)

            print(f"┌{left}┬{right}┐")
            for label, value in details:
                print(f"│ {label:<{labelWidth}} │ {str(value):<{valueWidth}} │")
            print(f"└{left}┴{right}┘\n")

        while True:
            choice = self._prompt("Do you want to edit this book? (Y/N): ").lower()

            if choice in ("n", "back"):
                return

            if choice == "y":
                self.fancyTerminal.bannerClear()
                if len(matchingBooks) == 1:
                    self.modifyBook(book=matchingBooks[0])
                else:
                    self.modifyBook(matchingBooks=matchingBooks)
                return

            self.fancyTerminal.resetAfterError("Please enter Y or N.")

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
            return True

        self.fancyTerminal.resetAfterError("Could not update the book.")
        return False

    def registerNewPhysicalCopy(self):
        """Staff can register a new physical copy of a book"""
        print("Register New Physical Copy:\n")

        try:
            while True:
                try:
                    bookIDInput = self._prompt("Enter Book ID: ")
                    if bookIDInput == "back":
                        return
                    bookID = int(bookIDInput)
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
                if branchID == "back":
                    return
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
                    return

                self.fancyTerminal.bannerClear()
                print("Physical copy successfully added!\n")
                details = [
                    ("Copy ID", copyID),
                    ("Book ID", book.bookID),
                    ("Title", book.bookName),
                    ("Branch ID", branchID),
                ]
                labelWidth = max(len(label) for label, _ in details)
                valueWidth = max(len(str(value)) for _, value in details)
                left = "─" * (labelWidth + 2)
                right = "─" * (valueWidth + 2)

                print(f"┌{left}┬{right}┐")
                for label, value in details:
                    print(f"│ {label:<{labelWidth}} │ {str(value):<{valueWidth}} │")
                print(f"└{left}┴{right}┘")
                input("\nPress Enter to go back: ")
                break

        except QuitInput:
            pass

        return

    def viewPhysicalCopiesofBook(self):
        """Display the physical copies of a selected book."""

        while True:
            print("View Physical Copies of a Book:\n")
            bookIDInput = self._prompt("Enter Book ID: ")

            if bookIDInput == "back":
                return

            if not bookIDInput.isdecimal():
                self.fancyTerminal.resetAfterError(
                    "Please enter a number for the Book ID."
                )
                continue

            bookID = int(bookIDInput)
            selectedBook = self.logicWrapper.infoBook(bookID)
            if selectedBook is None:
                self.fancyTerminal.resetAfterError("Book not found.")
                continue

            copies = self.logicWrapper.listBookCopies(bookID)
            if not copies:
                self.fancyTerminal.resetAfterError("No physical copies found.")
                continue

            break

        self.fancyTerminal.bannerClear()
        print(f"Physical copies of {selectedBook.bookName}\n")

        copyWidth = max(len("Copy ID"), max(len(str(copy.copyID)) for copy in copies))
        branchWidth = max(
            len("Branch ID"), max(len(str(copy.copyLoc)) for copy in copies)
        )
        left = "─" * (copyWidth + 2)
        right = "─" * (branchWidth + 2)

        print(f"┌{left}┬{right}┐")
        print(f"│ {'Copy ID':<{copyWidth}} │ {'Branch ID':<{branchWidth}} │")
        print(f"├{left}┼{right}┤")
        for copy in copies:
            print(
                f"│ {str(copy.copyID):<{copyWidth}} │ {str(copy.copyLoc):<{branchWidth}} │"
            )
        print(f"└{left}┴{right}┘")
        input("Press 'Enter' to go back: ")

    def registerNewAuthor(self):
        """Registering a new author and saving the info"""
        try:
            while True:
                print("Register New Author:\n")
                authorName = self._prompt("Enter author's name or pen name: ").strip()

                if not authorName:
                    self.fancyTerminal.resetAfterError("Please enter an author name.")
                    continue

                while True:
                    try:
                        authorYear = int(self._prompt("Enter author's birth year: "))
                        break
                    except ValueError:
                        self.fancyTerminal.resetAfterError(
                            "Please enter a valid birth year."
                        )

                author = Author(authorName=authorName, authorYear=authorYear)
                savedAuthor = self.logicWrapper.registerAuthor(author)

                print("\nAuthor registered successfully!")
                print(f"Author ID: {savedAuthor.authorID}")

                while True:
                    choice = (
                        self._prompt(
                            "\n[R] Register another author | [B] Back to Book Menu: "
                        )
                        .strip()
                        .lower()
                    )

                    if choice == "b":
                        return
                    if choice == "r":
                        self.fancyTerminal.bannerClear()
                        break

                    print("Please enter R or B.")
        except QuitInput:
            return

    def modifyAuthor(self):
        """Modify Author info"""

        print("Modify an Author:\n")

        while True:
            authorIDModify = self._prompt("Enter the author's ID: ")
            if authorIDModify == "back":
                return

            try:
                authorID = int(authorIDModify)
            except ValueError:
                self.fancyTerminal.resetAfterError(
                    "Please enter a number for Author ID."
                )
                continue

            selectedAuthor = self.logicWrapper.findAuthorByID(authorID)
            if selectedAuthor is None:
                print("Author not found. Please enter a valid author ID.")
                continue

            break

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
        """Register a new category and offer the next action."""

        while True:
            print("Register New Category:\n")
            newCategoryName = self._prompt("Enter category name: ").strip()

            if newCategoryName == "back":
                return

            if not newCategoryName:
                print("Please enter a category name.")
                continue

            category = Category(categoryName=newCategoryName)
            try:
                savedCategory = self.logicWrapper.registerCategory(category)
            except ValueError as error:
                print(error)
                continue

            print(f"\nCategory registered successfully: {savedCategory.categoryName}")

            while True:
                choice = (
                    self._prompt(
                        "\n[R] Register another category | [B] Back to Book Menu: "
                    )
                    .strip()
                    .lower()
                )

                if choice in ("b", "back"):
                    return

                if choice == "r":
                    self.fancyTerminal.bannerClear()
                    break

                print("Please enter R or B.")

    def modifyCategory(self):
        """Modify Category Info"""

        print("Modify Category:\n")

        currentCategoryName = self._prompt("Enter the current category name: ")
        if currentCategoryName == "back":
            return
        if not currentCategoryName:
            self.fancyTerminal.resetAfterError(
                "Please enter the current category name."
            )
            return self.modifyCategory()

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
            return self.modifyCategory()

        print(f"\nCurrent category name: {selectedCategory.categoryName}")

        newCategoryName = self._prompt("Enter a new category name: ")
        if newCategoryName == "back":
            return

        if not newCategoryName:
            self.fancyTerminal.resetAfterError("Please enter a new category name.")
            return self.modifyCategory()

        if self.logicWrapper.editCategory(
            currentCategoryName, newCategoryName
        ):  ## does this return true or false?
            print("Category updated successfully.")  ## wont see this
        else:
            print("Could not update the category.")  ## or this
        input("Press Enter to continue")
