from src.models.book import Book

class BookUI:
    def __init__(self, logicWrapper):
        self.logicWrapper = LogicWrapper
        pass

    def menuBook(self):
        while True:
            print(
            "Book:\n"
            "[1] Register New Book\n"
            "[2] List of all Books \n"
            "[3] Register New Physical-Copy \n"
            "[4] View Phusical Copies of a Book\n"
            "[5] Book Return\n "
            "[6] Register New Author\n"
            "[7] Modify a Author\n"
            "[8] Register New Catagory\n"
            "[9] Modify a Catagory\n"
            )

            choice = input("Please choose an action [1-9]:\t")
            print()

            if choice == "1":
                #RegisterNewBook
                break
            
            elif choice == "2":
                #ListofallBooks
                break
            
            elif choice == "3":
                #RegisterNewPhysical-Copy
                break
            
            elif choice == "4":
                #ViewPhysicalCopiesofaBook
                break
            
            elif choice == "5":
                #BookReturn
                break
            
            elif choice == "6":
                #RegisterNewAUthor
                break

            elif choice == "7":
                #ModifyaAthor
                break

            elif choice == "8":
                #RegisterNewCetagory
                break
            
            elif choice == "9":
                #ModifyaCatagory
                break

            else:
                print("Invalid input, Please try again")

            
            
            
                    
        
        
        
        
        
        
        
        


        