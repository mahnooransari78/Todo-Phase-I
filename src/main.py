#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application v2.0.

This module contains the main application loop that handles the interactive
menu interface with arrow-key navigation, Enter selection, and Q/Esc exit.
"""

import os
import sys
from todo import TodoManager
from menu import InteractiveMenu
from input_handler import get_key


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    """
    Main application function that starts the todo app menu loop.
    """
    todo_manager = TodoManager()
    menu = InteractiveMenu(todo_manager)

    # Clear screen and show initial menu
    clear_screen()
    print("TODO APPLICATION")
    print("================")
    menu.display_menu()

    while True:
        try:
            # Get keyboard input from the menu system
            result = menu.handle_input()

            # If result is None, continue the loop (menu is still active)
            # If result is False, exit the application
            if result is False:
                print("\nGoodbye!")
                break
            elif result is True:
                # Refresh menu display after an operation
                clear_screen()
                menu.display_menu()
            else:
                # Display any other result message
                if result:
                    input(f"\n{result}\nPress Enter to continue...")
                    clear_screen()
                    menu.display_menu()

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()