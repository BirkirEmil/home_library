import os # there is a better way to do this


class Colours:
    HEADER = '\033[95m'
    GRAY = '\033[90m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class FancyTerminal:
    """TUI management.
    Handles everything related to the text user interface.
    It clears the screen, builds the banner, handles printing errors and makes bread crumbs.
    """

    def __init__(self) -> None:
        self.trail = ["Main Menu"]

# Crumbs
    def add_crumb(self, crumb: str) -> None:
        """Adds a crumb to the list"""
        self.trail.append(crumb)

    def pop_crumb(self) -> None:
        """Removes a crumb to the list"""
        if len(self.trail) > 1:
            self.trail.pop()

    def reset_crumbs(self) -> None:
        """Removes everything from the crumb list."""
        self.trail = ["Main Menu"]

    def crumbs(self) -> str:
        """Builds the crumbs"""
        return ">".join(self.trail)

# Banner and screen
    def clear_screen(self) -> None: # there is a better way to do this.
            """Removes everything from the terminal."""
            if os.name =="nt":
                os.system("cls")
            else:
                os.system("clear")

    def create_banner(self) -> None:
        """Shows the banner and breadcrumbs on top."""
        print(
            f"┌{"─"*12}┬{"─"*55}┐\n"
            f"│{" "*12}│   {Colours.GRAY}{"Press 'q' at any point to go back": <52}{Colours.ENDC}│\n"
            f"│   {Colours.HEADER}{" /-/|":<9}{Colours.ENDC}├{"─"*55}┤\n"
            f"│   {Colours.HEADER}{"/_/ |":<9}{Colours.ENDC}│   {Colours.HEADER}{"Birkir's Library System":<52}{Colours.ENDC}│\n"
            f"│   {Colours.HEADER}{"| |/|":<9}{Colours.ENDC}│   {"Get a Glimpse With G.Lib-S":<52}│\n"
            f"│   {Colours.HEADER}{"|^| |":<9}{Colours.ENDC}│{" ":<55}│\n"
            f"│   {Colours.HEADER}{"|_|/ ":<9}{Colours.ENDC}│   {self.crumbs():<52.52}│\n"
            f"│{" "*12}│{" "*55}│\n"
            f"└{"─"*12}┴{"─"*55}┘\n"
            )
    
#Position	Left	Middle	Right
#Top        ┌       ┬       ┐
#Separator	├       ┼       ┤
#Bottom     └       ┴       ┘

    def clear_and_create_banner(self) -> None:
        """"Clears the screen and shows the banner and breadcrumbs on top."""
        self.clearScreen()
        self.topBanner()

    def reset_after_error(self, errorMessage) -> None:
        """Redraw the banner and display the error message."""
        self.bannerClear()
        print(f"{Colours.WARNING}{errorMessage}{Colours.ENDC}")
        print()
