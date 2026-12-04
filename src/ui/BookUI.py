from models.book import Book
from ui.Terminal import FancyTerminal
from models.category import Category
from models.author import Author


class BookUI:
    def __init__(self, fancyTerminal: FancyTerminal, logicWrapper):
        self.fancyTerminal = fancyTerminal
        self.logicWrapper = logicWrapper
        pass

    def menuBook(self):
        while True:
            self.fancyTerminal.topBanner()
            print(
                "Book:\n\n"
                "[1] Register New Book:\n"
                "[2] List of all Books:\n"
                "[3] Register New Physical-Copy:\n"
                "[4] View Physical Copies of a Book:\n"
                "[5] Register New Author:\n"
                "[6] Modify a Author:\n"
                "[7] Register New Catagory:\n"
                "[8] Modify a Catagory:\n"
            )

            choice = input("Please choose an action [1-8]:\t")
            print()

            if choice == "1":
                self.registerNewBook()
                break

            elif choice == "2":
                self.listAllBooks()
                break

            elif choice == "3":
                self.registerNewPhysicalCopy()
                break

            elif choice == "4":
                self.viewPhysicalCopiesofBook()
                break

            elif choice == "5":
                self.registerNewAuthor()
                break

            elif choice == "6":
                self.modifyAuthor()
                break

            elif choice == "7":
                self.registerNewCategory()
                break

            elif choice == "8":
                self.modifyCategory()
                break

            else:
                print("Invalid input, Please try again")

    def registerNewBook(self):
        """Register New Book.
        Gets information about the new book and sends it to the wrapper."""
        self.fancyTerminal.topBanner()
        print("Register New Book:\n")
        bookTitle = input("Enter Book Title: ").strip()
        bookISBN = input("Enter ISBN: ").strip()
        if not bookISBN.isdigit():
            print("Please enter an ISBN using digits only.")
            return
        bookAuthor = input("Enter Author: ").strip()
        try:
            authorID = int(input("Enter Author ID: ").strip())
        except ValueError:
            print("Please enter a number for Author ID.")
            return

        bookCategory = input("Enter Category: ").strip()

        try:
            categoryID = int(input("Enter Category ID: ").strip())
        except ValueError:
            print("Please enter a number for Category ID.")
            return

        try:
            bookPublicationYear = int(input("Enter Publication Year: "))
        except ValueError:
            print("Please enter a valid publication year.")
            return

        confirmation = (
            input("Do You Want To Register This Book? (Y/N): ").strip().upper()
        )
        if confirmation != "Y":
            return

        book = Book(
            bookName=bookTitle,
            bookYear=bookPublicationYear,
            bookAuthor=bookAuthor,
            bookISBN=bookISBN,
            bookCategory=bookCategory,
            categoryID=categoryID,
            authorID=authorID,
        )
        savedBook = self.logicWrapper.registerBook(book)

        print("\nBook Registered Successfully!\n")
        print(f"Book ID: {savedBook.bookID}")
        print(f"Title: {bookTitle}")
        print(f"Author: {bookAuthor}")
        print(f"Publication Year: {bookPublicationYear}")
        print(f"Category: {bookCategory}")
        print(f"ISBN: {bookISBN}")

    def listAllBooks(self):
        """Staff can see lists of all registered books,
        they can see the book ID, book category, the year it was published and the books category
        """

        self.fancyTerminal.topBanner()
        books = self.logicWrapper.listBook()
        if not books:
            print("No books registered.")
            return

        print("List of all Books:\n")
        print("ID | Title | Author | Year | Category | ISBN")

        for book in books:
            print(
                f"{book.bookID} | {book.bookName} | {book.bookAuthor} | "
                f"{book.bookYear} | {book.bookCategory} | {book.bookISBN}"
            )

        print("Search for a Book: ")
        print(
            "Book:\n"
            "[1] Search by ID:\n"
            "[2] Search by Title:\n"
            "[3] Search by Author: \n"
            "[4] Search by Category:\n"
            "[5] Search by ISBN:\n"
        )
        choice = input("Please choose an action [1-5]").strip()

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice.")
            return

        if choice == "1":
            search = input("Please enter book ID: ").strip()
            matchingBooks = [book for book in books if str(book.bookID) == search]

        elif choice == "2":
            search = input("Please enter book title: ").strip().casefold()
            matchingBooks = [
                book for book in books if search in book.bookName.casefold()
            ]

        elif choice == "3":
            search = input("Please enter book author: ").strip().casefold()
            matchingBooks = [
                book for book in books if search in str(book.bookAuthor).casefold()
            ]

        elif choice == "4":
            search = input("Please enter book category: ").strip().casefold()
            matchingBooks = [
                book for book in books if search in book.bookCategory.casefold()
            ]

        elif choice == "5":
            search = input("Please enter book ISBN").strip()
            matchingBooks = [book for book in books if str(book.bookISBN) == search]

        else:
            print("Invalid choice: ")
            return

        if not search or not matchingBooks:
            print("No books found.")
            return

        for book in matchingBooks:
            print(f"\nBook ID: {book.bookID}")
            print(f"\n Title: {book.bookName}")
            print(f"\n ISBN: {book.bookISBN}")
            print(f"\n Author: {book.bookAuthor}")
            print(f"\n Category: {book.bookCategory}")
            print(f"\n Publication Year:{book.bookYear}")

    def registerNewPhysicalCopy(self):
        """Staff can register a new physical copy of a book"""

        self.fancyTerminal.topBanner()
        print("Register New Physical Copy:\n")
        bookID = input("Enter Book ID: ").strip()
        books = self.logicWrapper.listBook()
        selectedBook = None

        for book in books:
            if str(book.bookID) == bookID:
                selectedBook = book
                break

        if selectedBook is None:
            print("Book not found.")
            return

        print(f"Title: {selectedBook.bookName}")

    def viewPhysicalCopiesofBook(self):
        """Staff can view all physical copies of"""

        self.fancyTerminal.topBanner()
        print("View Physical Copies of a Book: ")
        bookID = input("Enter Book ID: ").strip()

        if not bookID.isdecimal():
            print("Please enter a number for the Book ID: ")
            return

        bookID = int(bookID)
        books = self.logicWrapper.listBook()
        selectedBook = None

        for book in books:
            if book.bookID == bookID:
                selectedBook = book
                break

        if selectedBook is None:
            print("Book not found.")
            return

        print("\nBook found:")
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
        """"""

        self.fancyTerminal.topBanner()
        print("Register New Author: \n")
        newAuthorName = input("Enter Authors name or pen name: ").strip()

        if not newAuthorName:
            print("Please enter Authors name: ")
            return

        try:
            authorYear = int(input("Enter author's birth year: ").strip())
        except ValueError:
            print("Please enter a valid birth year. ")
            return

        author = Author(authorName=newAuthorName, authorYear=authorYear)
        savedAuthor = self.logicWrapper.registerAuthor(author)

        print(f"\n Author registered successfully!")
        print(f"\n Author ID: {savedAuthor.authorID}")

    def modifyAuthor(self):
        """Modify Author info"""

        self.fancyTerminal.topBanner()
        print("Modify an Author:\n")
        authorIDModify = input("Enter the author’s ID: ").strip()

        authors = self.logicWrapper.listAuthors()
        selectedAuthor = None

        for author in authors:
            if str(author.authorID) == authorIDModify:
                selectedAuthor = author
                break

        if selectedAuthor is None:
            print("Author not found.")
            return

        print(f"Modifying Author with the ID {authorIDModify}:")
        print(f"Current author name: {selectedAuthor.authorName}")
        newAuthorName = input("Enter the updated name or pen name: ").strip()

        if not newAuthorName:
            print("Please enter an author name. ")
            return

        selectedAuthor.authorName = newAuthorName
        self.logicWrapper.editAuthor(selectedAuthor)
        print("Author updeated successfully!")

    def registerNewCategory(self):
        """"""

        self.fancyTerminal.topBanner()
        print("Register New Category:\n")
        newCategoryName = input("Enter category name: ").strip()

        if newCategoryName == "":
            print("Please enter a category name.")
            return

        category = Category(categoryName=newCategoryName)
        savedCategory = self.logicWrapper.registerCategory(category)

        print(f"\n Category registered successfully!")
        print(f"\n Category ID: {savedCategory.categoryID}")

    def modifyCategory(self):
        """Modify Category Info"""

        self.fancyTerminal.topBanner()
        print("Modify Category:\n")
        currentCategoryName = input("Enter the current category name: ").strip()

        if not currentCategoryName:
            print("Please enter the current category name.")
            return

        categories = self.logicWrapper.listCategories()
        selectedCategory = None

        for category in categories:
            if category.categoryName.casefold() == currentCategoryName.casefold():
                selectedCategory = category
                break
        
        if selectedCategory is None:
            print("Category not found.")
            return

        print(f"\nCurrent category name: {selectedCategory.categoryName}")
        newCategoryName = input("Enter a new category name: ").strip()

        if not newCategoryName:
            print("Please enter a new category name.")
            return

        selectedCategory.categoryName = newCategoryName
        if self.logicWrapper.editCategory(selectedCategory):
            print("Category updated successfully.")
        else:
            print("Could not update the category.")