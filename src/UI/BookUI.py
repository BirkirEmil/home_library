bookList = [["Ronja", 123, "Karólína Jónsdóttir", "hryllingur", 2000], ["Ronja", 123, "Karólína Jónsdóttir", "hryllingur", 2000]]

class BookUI:
    def __init__(self, title: str, ISBN: str, author: str, category: str, year: int):
        self.title = title
        self.ISBN = ISBN
        self.author = author
        self.category = category
        self.year = year

    print("[1]Register new book \n"
    "[2]List of all books \n"
    "[3]Register new book \n"
    "[4]View list of physical \n"
    "[5]Book return \n"
    "[6]Register a new author \n"
    "[7]Modify a author \n"
    "[8]Register a new author \n"
    "[9]Modify a category")

    selection = int(input("Please choose an action[1-9]: ").strip())

    def regBook():
        enterBook = input("Enter book title: ").strip()
        enterISBN = input("Enter book ISBN: ").strip()
        enterAuthor = input("Enter author name: ").strip()
        enterCategory = input("Enter category: ").strip()
        enterYear = input("Enter year of publication: ").strip()
        bookList.append([enterBook,enterISBN,enterAuthor,enterCategory, enterYear])

        return enterBook,enterISBN, enterAuthor, enterCategory, enterYear

    def listBooks(bookList: list):
        for i in bookList:
            print(i)
        return
    def infoBook():
        return
    def editBook():
        return
    def regCopy():
        return
    def listBookCopies():
        return
    def regAuthor():
        return
    def regCategory():
        return
    def editAuthor():
        return
    def editCategory():
        return

    if selection == 1:
        regBook()
    elif selection == 2:
        listBooks(bookList)

    anotherSelection = input("Viltu ")

    def __str__(self):
        return f"({self.title}, {self.ISBN}, {self.author}, {self.category}, {self.year})"
    