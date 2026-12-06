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
        """Shows the banner and breadcrumbs on top"""
        
        print(
            f"┌{"─"*68}┐\n"
            f"│   {" /-/|":<15}{" ":<50}│\n"
            f"│   {"/_/ |":<15}{"Greatest Library System":<50}│\n"
            f"│   {"| |/|":<15}{"Get a Glimpse With G.Lib-S":<50}│\n"
            f"│   {"|^| |":<15}{" ":<50}│\n"
            f"│   {"|_|/ ":<15}{"BREADCRUMBS COME HERE":<50}│\n"
            f"└{"─"*68}┘\n"
            )
    
#Position	Left	Middle	Right
#Top        ┌       ┬       ┐
#Separator	├       ┼       ┤
#Bottom     └       ┴       ┘

    def bannerClear(self) -> None:
        """"Clears the screen and shows the banner and breadcrumbs on top"""

        self.clearScreen()
        self.topBanner()

    def resetAfterError(self, errorMessage) -> None:
        self.bannerClear()
        print(errorMessage)
        print()