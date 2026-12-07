from models.exceptions import LibraryError, QuitInput
from models.book import Book
from ui.Terminal import FancyTerminal
from models.category import Category
from models.author import Author


class BookUI:
    def __init__(self,  _prompt: Callable, menuMainMenu: Callable, fancyTerminal: FancyTerminal, logicWrapper):
        self.menuMainMenu: Callable = menuMainMenu
        self._prompt: Callable = _prompt
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper

    def menuBook(self) -> None:
        while True:
            self.fancyTerminal.bannerClear()
            print(
                "Book:\n\n"
                "[1] Register New Book\n"
                "[2] List of all Books\n"
                "[3] Register New Physical-Copy\n"
                "[4] View Physical Copies of a Book\n"
                "[5] Register New Author\n"
                "[6] Modify a Author\n"
                "[7] Register New Catagory\n"
                "[8] Modify a Catagory\n"
            )

            try:
                choice: str = self._prompt("Please choose an action [1-8]: ")
                print()

                if choice == "1":
                    self.fancyTerminal.bannerClear()
                    self.registerNewBook()
                    break

                elif choice == "2":
                    self.fancyTerminal.bannerClear()
                    self.listAllBooks()
                    break

                elif choice == "3":
                    self.fancyTerminal.bannerClear()
                    self.registerNewPhysicalCopy()
                    break

                elif choice == "4":
                    self.fancyTerminal.bannerClear()
                    self.viewPhysicalCopiesofBook()
                    break

                elif choice == "5":
                    self.fancyTerminal.bannerClear()
                    self.registerNewAuthor()
                    break

                elif choice == "6":
                    self.fancyTerminal.bannerClear()
                    self.modifyAuthor()
                    break

                elif choice == "7":
                    self.fancyTerminal.bannerClear()
                    self.registerNewCategory()
                    break

                elif choice == "8":
                    self.fancyTerminal.bannerClear()
                    self.modifyCategory()
                    break

                else:
                    print("Invalid input, Please try again")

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
                    self.fancyTerminal.resetAfterError("Please enter an ISBN using digits only.")
                    continue
                try:
                    authorID = int(self._prompt("Enter Author ID: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError("Please enter a number for Author ID.")
                    continue
                except QuitInput:
                    self.menuBook()

                for author in self.logicWrapper.listAuthors(): ## this should be in the logic layer
                    if author.authorID == authorID:
                        bookAuthor = author.authorName 
                        break
                else:
                    self.fancyTerminal.resetAfterError("Author not found.")
                    continue
                try:
                    bookCategory = self._prompt("Enter Category: ")
                    bookPublicationYear = int(self._prompt("Enter Publication Year: "))
                except ValueError:
                    self.fancyTerminal.resetAfterError("Please enter a valid publication year.")
                    continue
                except QuitInput:
                    self.menuBook()

                confirmation = (input("Do You Want To Register This Book? (Y/N): ").strip().lower())
                if confirmation != "y":
                    return

                book: Book = Book(
                    bookName=bookTitle,
                    bookYear=bookPublicationYear,
                    bookAuthor=bookAuthor,
                    bookISBN=bookISBN,
                    bookCategory=bookCategory,
                    authorID=authorID,
                )
                savedBook = self.logicWrapper.registerBook(book)

                print("\nBook Registered Successfully!\n") ## needs to be tested
                print(f"Book ID: {savedBook.bookID}")
                print(f"Title: {bookTitle}")
                print(f"Author: {bookAuthor}")
                print(f"Publication Year: {bookPublicationYear}")
                print(f"Category: {bookCategory}")
                print(f"ISBN: {bookISBN}")
        except QuitInput:
                self.menuBook()

    def listAllBooks(self): ## needs to be tested when ready
        """Staff can see lists of all registered books,
        they can see the book ID, book category, the year it was published and the books category
        """

        books = self.logicWrapper.listBook()
        if not books:
            print("No books registered.")
            return

        print("List of all Books:\n") ## i think we should skip this step, wayyy too many books and too much data on the screen
        print("ID | Title | Author | Year | Category | ISBN")

        for book in books:
            print(
                f"{book.bookID} | {book.bookName} | {book.bookAuthor} | "
                f"{book.bookYear} | {book.bookCategory} | {book.bookISBN}"
            )

        print("Search for a Book: ") ## needs to be tested
        print(
            "Book:\n"
            "[1] Search by ID:\n"
            "[2] Search by Title:\n"
            "[3] Search by Author: \n"
            "[4] Search by Category:\n"
            "[5] Search by ISBN:\n"
        )
        try:
            choice = self._prompt("Please choose an action [1-5]")
        except QuitInput:
            self.menuBook()
            if choice not in ["1", "2", "3", "4", "5"]:
                self.fancyTerminal.resetAfterError("Invalid choice.")
                self.listAllBooks()

            if choice == "1":
                try:
                    search = self._prompt("Please enter book ID: ")
                except QuitInput:
                    self.menuBook()
                matchingBooks = [book for book in books if str(book.bookID) == search]

            elif choice == "2":
                try:
                    search = self._prompt("Please enter book title: ").casefold()
                except QuitInput:
                    self.menuBook()
                matchingBooks = [
                    book for book in books if search in book.bookName.casefold()
                ]

            elif choice == "3":
                try:
                    search = self._prompt("Please enter book author: ").casefold()
                except QuitInput:
                    self.menuBook()
                matchingBooks = [
                    book for book in books if search in str(book.bookAuthor).casefold()
                ]

            elif choice == "4":
                try:
                    search = self._prompt("Please enter book category: ").casefold()
                except QuitInput:
                    self.menuBook()
                matchingBooks = [
                    book for book in books if search in book.bookCategory.casefold()
                ]

            elif choice == "5":
                try:
                    search = self._prompt("Please enter book ISBN")
                except QuitInput:
                    self.menuBook()
                matchingBooks = [book for book in books if str(book.bookISBN) == search]

            else:
                self.fancyTerminal.resetAfterError("Invalid choice: ")
                self.listAllBooks()

            if not search or not matchingBooks:
                self.fancyTerminal.resetAfterError("No books found.")
                self.listAllBooks()

            for book in matchingBooks: ## needs to be tested
                print(f"\nBook ID: {book.bookID}")
                print(f"\n Title: {book.bookName}")
                print(f"\n ISBN: {book.bookISBN}")
                print(f"\n Author: {book.bookAuthor}")
                print(f"\n Category: {book.bookCategory}")
                print(f"\n Publication Year:{book.bookYear}")

    def registerNewPhysicalCopy(self):
        """Staff can register a new physical copy of a book"""

        print("Register New Physical Copy:\n")
        try:
            bookID = self._prompt("Enter Book ID: ")
        except QuitInput:
            self.menuBook()
        books = self.logicWrapper.listBook() ## what?
        selectedBook = None

        for book in books: ## should be in logic ot data
            if str(book.bookID) == bookID:
                selectedBook = book
                break

        if selectedBook is None: ## also logic or data, and use raise with an appropriate error
            print("Book not found.")
            return

        print(f"Title: {selectedBook.bookName}") ## and that it was successfully made

    def viewPhysicalCopiesofBook(self):
        """Staff can view all physical copies of a book"""

        print("View Physical Copies of a Book: ")
        try:
            bookID = self._prompt("Enter Book ID: ")
        except QuitInput:
            self.menuBook()

        if not bookID.isdecimal(): ## is digit instead?
            self.fancyTerminal.resetAfterError("Please enter a number for the Book ID: ")
            self.viewPhysicalCopiesofBook()

        bookID = int(bookID)
        books = self.logicWrapper.listBook() ## missing?
        selectedBook = None ## huh?

        for book in books: ## logic or data
            if book.bookID == bookID:
                selectedBook = book
                break

        if selectedBook is None: ## also logic or data
            self.fancyTerminal.resetAfterError("Book not found.")
            self.viewPhysicalCopiesofBook()

        print("\nBook found:") ## needs to be tested
        print(f"Title: {selectedBook.bookName}")
        print(f"Author: {selectedBook.bookAuthor}")

        copies = self.logicWrapper.listBookCopies(bookID)
        if not copies:
            self.fancyTerminal.resetAfterError("No physical copies found.")
            self.viewPhysicalCopiesofBook()

        print("\nCopy ID | Branch ID") ## also needs testing
        for copy in copies:
            print(f"{copy.copyID} | {copy.copyLoc}")

    def registerNewAuthor(self):
        """""" ## obvious
        print("Register New Author: \n")
        try:
            newAuthorName = self._prompt("Enter Authors name or pen name: ")
        except QuitInput:
            self.menuBook()
        if not newAuthorName: ## what?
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

        print(f"\n Author registered successfully!") ## needs testing
        print(f"\n Author ID: {savedAuthor.authorID}") ## also, what if file not found?

    def modifyAuthor(self):
        """Modify Author info"""

        print("Modify an Author:\n")
        try:
            authorIDModify = self._prompt("Enter the author’s ID: ")
        except QuitInput:
            self.menuBook()
        authors = self.logicWrapper.listAuthors()
        selectedAuthor = None

        for author in authors:
            if str(author.authorID) == authorIDModify: # logic/data
                selectedAuthor = author
                break ## break?

        if selectedAuthor is None:
            self.fancyTerminal.resetAfterError("Author not found.")
            self.modifyAuthor()

        print(f"Modifying Author with the ID {authorIDModify}:")
        print(f"Current author name: {selectedAuthor.authorName}")
        try:
            newAuthorName = input("Enter the updated name or pen name: ")
        except QuitInput:
            self.modifyAuthor()
        if not newAuthorName: ## i dont understand :(
            self.fancyTerminal.resetAfterError("Please enter an author name. ")
            self.modifyAuthor()

        selectedAuthor.authorName = newAuthorName
        self.logicWrapper.editAuthor(selectedAuthor)
        print("Author updated successfully!") # maybe print the new name and do a input(press anything to go back)?

    def registerNewCategory(self):
        """"""

        print("Register New Category:\n")
        try:
            newCategoryName = self._prompt("Enter category name: ")
        except QuitInput:
            self.menuBook()
        if newCategoryName == "":
            self.fancyTerminal.resetAfterError("Please enter a category name.")
            self.registerNewCategory()

        category = Category(categoryName=newCategoryName)
        savedCategory = self.logicWrapper.registerCategory(category)

        print(f"\n Category registered successfully!")
        print(f"\n Category ID: {savedCategory.categoryID}") # user wont be able to read this in time

    def modifyCategory(self):
        """Modify Category Info"""

        print("Modify Category:\n")
        try:
            currentCategoryName = self._prompt("Enter the current category name: ")
        except QuitInput:
            self.menuBook()
        if not currentCategoryName:
            self.fancyTerminal.resetAfterError("Please enter the current category name.")
            self.modifyCategory()

        categories = self.logicWrapper.listCategories()
        selectedCategory = None

        for category in categories:
            if category.categoryName.casefold() == currentCategoryName.casefold(): ## dataprobably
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

        selectedCategory.categoryName = newCategoryName
        if self.logicWrapper.editCategory(selectedCategory): ## does this return true or false?
            print("Category updated successfully.") ## wont see this
        else:
            print("Could not update the category.") ## or this
