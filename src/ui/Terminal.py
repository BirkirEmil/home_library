import os

class FancyTerminal:
    """TUI management.
    Handles everything related to the text user interface.
    It clears the screen, builds the banner, handles printing errors and makes bread crumbs.
    """
    def __init__(self):
        self.trail = ["Main Menu"]


    def addCrumb(self, crumb: str) -> None:
        self.trail.append(crumb)

    def removeCrumb(self) -> None:
        if len(self.trail) > 1:
            self.trail.pop()

    def resetCrumbs(self) -> None:
        self.trail = ["Main Menu"]

    def crumbs(self) -> str:
        return ">".join(self.trail)


    def clearScreen(self) -> None:
            """Removes everything from the terminal"""

            if os.name =="nt":
                os.system("cls")
            else:
                os.system("clear")

    def topBanner(self) -> None:
        """Shows the banner and breadcrumbs on top"""
        
        print(
            f"┌{"─"*12}┬{"─"*55}┐\n"
            f"│{" "*12}│   {"Press 'q' at any point to go back": <52}│\n"
            f"│   {" /-/|":<9}├{"─"*55}┤\n"
            f"│   {"/_/ |":<9}│   {"Greatest Library System":<52}│\n"
            f"│   {"| |/|":<9}│   {"Get a Glimpse With G.Lib-S":<52}│\n"
            f"│   {"|^| |":<9}│{" ":<55}│\n"
            f"│   {"|_|/ ":<9}│   {self.crumbs():<52.52}│\n"
            f"│{" "*12}│{" "*55}│\n"
            f"└{"─"*12}┴{"─"*55}┘\n"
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