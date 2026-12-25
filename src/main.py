"""Starts the system.

Run it from this folder with: python main.py
"""

from ui.MainMenuUI import MainMenuUI


def main() -> None:
    """Call the main menu and run it."""
    menu: MainMenuUI = MainMenuUI()
    menu.main_menu()

if __name__ == "__main__":
    main()
