class BookUI:
    def __init__(self, title, ISBN, author, category):
        title : str = self.title
        ISBN : str = self.ISBN
        author : str = self.author
        category : str = self.category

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

        return enterBook,enterISBN, enterAuthor, enterCategory, enterYear

    def listBooks():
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

print(BookUI.regBook())
    