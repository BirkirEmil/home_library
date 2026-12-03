"""Starts the system.
Run it from this folder with: python main_birkir.py
"""

from ui.MainMenuUI import MainMenuUI

print("Initiating programme!")

def main() -> None:
    """Create the main menu and run it."""
    menu: MainMenuUI = MainMenuUI()
    menu.menuMainMenu()

if __name__ == "__main__":
    main()
