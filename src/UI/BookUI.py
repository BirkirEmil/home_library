from src.models.book import Book

class BookUI:
    def __init__(self, logicWrapper):
        self.logicWrapper = logicWrapper
        pass

    def menuBook(self):
        while True:
            print(
            "Book:\n"
            "[1] Register New Book:\n"
            "[2] List of all Books:\n"
            "[3] Register New Physical-Copy:\n"
            "[4] View Physical Copies of a Book:\n"
            "[5] Book Return:\n "
            "[6] Register New Author:\n"
            "[7] Modify a Author:\n"
            "[8] Register New Catagory:\n"
            "[9] Modify a Catagory:\n"
            )

            choice = input("Please choose an action [1-9]:\t")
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
                self.bookReturn()
                break
            
            elif choice == "6":
                self.registerNewAuthor()
                break

            elif choice == "7":
                self.modifyAuthor()
                break

            elif choice == "8":
                self.registerNewCategory()
                break
            
            elif choice == "9":
                self.modifyCategory()
                break

            else:
                print("Invalid input, Please try again")

    def regNewBook(self):
        """Register New Book.
        Gets information about the new book and sends it to the wrapper."""
        print("Register New Book: ")
        bookTitle = input("Enter Book Title: ").strip()
        bookISBN  = input("Enter ISBN: ").strip()
        if not bookISBN.isdigit():
            print("Please enter an ISBN using digits only.")
            return
        bookAuthor = input("Enter Author: ").strip()
        bookCategory = input("Enter Category: ").strip()
        try: 
            bookPublicationYear = int(input("Enter Publication Year: "))
        except ValueError:
            print("Please enter a valid publication year.")
            return
        confirmation = input("Do You Want To Register This Book? (Y/N): ").strip().upper()
        if confirmation != "Y":
            return

        print("\nBook Registered Successfully!\n")
        print(f"Book ID: {bookID}")
        print(f"Title: {bookTitle}")
        print(f"Author: {bookAuthor}")
        print(f"Publication Year: {bookPublicationYear}")
        print(f"Category: {bookCategory}")
        print(f"ISBN: {bookISBN}")

    def listAllBooks(self, books):
        print("List of all Books:")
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
        choice = input("Please choose an action [1-5]").strip

    def registerNewPhysicalCopy(self):
        print("Register New Physical Copy: ")
        bookid = int(input("Enter Book ID: ")).strip().upper()

        selectedBook = None

       #VANTAR BOOK ID


    def viewPhysicalCopiesofBook(self):

    def bookReturn(self):

    def registerNewAuthor(self):

    def modifyAuthor(self):

    def registerNewCategory(self):

    def modifyCategory(self):

    
        
        
        


        