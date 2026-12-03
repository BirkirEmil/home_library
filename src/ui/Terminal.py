import os

class FancyTerminal:
    def __init__(self):
        pass

    def clearScreen(self) -> None: # for main menu
            """Removes everything from the terminal"""
            if os.name =="nt":
                os.system("cls")
            else:
                os.system("clear")

    def topBanner(self) -> None:
        """Clears the screan and shows the banner and breadcrumbs on top"""
        self.clearScreen()
        print(
            f"{"-"*56}\n"
            f"|   {" /-/|": <15} {" "*35}|\n"
            f"|   {"/_/ |": <15} THE LIBRARY SYSTEM {" "*16}|\n"
            f"|   {"| |/|": <15} {" "*35}|\n"
            f"|   {"|^| |": <15} {" "*35}|\n"
            f"|   {"|_|/": <14}  BREADCRUMBS COME HERE {" "*13}|\n"
            f"{"-"*56}\n"
            )