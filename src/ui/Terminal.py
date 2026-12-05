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
            f"{"─"*67}\n"
            f"│   {" /-/|":<15}{" ":<47}│\n"
            f"│   {"/_/ |":<15}{"Greatest Library System":<47}│\n"
            f"│   {"| |/|":<15}{"Get a Glimpse With G.Lib-S":<47}│\n"
            f"│   {"|^| |":<15}{" ":<47}│\n"
            f"│   {"|_|/ ":<15}{"BREADCRUMBS COME HERE":<47}│\n"
            f"{"─"*67}\n"
            )
    def bannerClear(self) -> None:
        """"Clears the screen and shows the banner and breadcrumbs on top"""

        self.clearScreen()
        self.topBanner()