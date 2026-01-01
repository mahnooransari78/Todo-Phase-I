#!/usr/bin/env python3
"""
Cross-platform keyboard input handler for the Todo Console Application v2.0.

This module provides functions for handling keyboard input across different
platforms (Windows, Linux, macOS) for arrow keys, Enter, Q, and Esc.
"""

import sys


def get_key():
    """
    Get a single keypress from the user without requiring Enter.
    This function automatically detects the platform and uses the appropriate method.

    Returns:
        str: The key pressed ('up', 'down', 'enter', 'q', 'escape', etc.)
    """
    if sys.platform == 'win32':
        # Windows implementation using msvcrt
        import msvcrt

        # Wait for a key to be pressed
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getch()

                # Check for special keys (arrow keys, etc.)
                if key == b'\x00' or key == b'\xe0':  # Special key prefix
                    key = msvcrt.getch()
                    if key == b'H':
                        return 'up'
                    elif key == b'P':
                        return 'down'
                elif key == b'\r':  # Enter key
                    return 'enter'
                elif key == b'\x1b':  # Escape key
                    return 'escape'
                else:
                    # Regular character
                    try:
                        char = key.decode('utf-8', errors='ignore').lower()
                    except:
                        char = key.lower().decode('utf-8', errors='ignore')

                    if char == 'q':
                        return 'q'
                    else:
                        # Return the character as is for other keys
                        return char
    else:
        # Unix/Linux/macOS implementation using termios
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            key = sys.stdin.read(1)

            if ord(key) == 3:  # Ctrl+C
                raise KeyboardInterrupt
            elif ord(key) == 27:  # ESC sequence
                # Check for arrow keys (ESC[A, ESC[B, etc.)
                key += sys.stdin.read(2)
                if key == '\x1b[A':
                    return 'up'
                elif key == '\x1b[B':
                    return 'down'
                else:
                    # Just ESC
                    return 'escape'
            elif ord(key) == 13:  # Enter key
                return 'enter'
            else:
                char = key.lower()
                if char == 'q':
                    return 'q'
                else:
                    return char
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def get_key_windows():
    """
    Windows-specific implementation for getting keypress.

    Returns:
        str: The key pressed ('up', 'down', 'enter', 'q', 'escape', etc.)
    """
    import msvcrt

    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch()

            # Check for special keys (arrow keys, etc.)
            if key == b'\x00' or key == b'\xe0':  # Special key prefix
                key = msvcrt.getch()
                if key == b'H':
                    return 'up'
                elif key == b'P':
                    return 'down'
            elif key == b'\r':  # Enter key
                return 'enter'
            elif key == b'\x1b':  # Escape key
                return 'escape'
            else:
                # Regular character
                try:
                    char = key.decode('utf-8', errors='ignore').lower()
                except:
                    char = key.lower().decode('utf-8', errors='ignore')

                if char == 'q':
                    return 'q'
                else:
                    return char


def get_key_unix():
    """
    Unix/Linux/macOS-specific implementation for getting keypress.

    Returns:
        str: The key pressed ('up', 'down', 'enter', 'q', 'escape', etc.)
    """
    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(sys.stdin.fileno())
        key = sys.stdin.read(1)

        if ord(key) == 3:  # Ctrl+C
            raise KeyboardInterrupt
        elif ord(key) == 27:  # ESC sequence
            # Check for arrow keys (ESC[A, ESC[B, etc.)
            key += sys.stdin.read(2)
            if key == '\x1b[A':
                return 'up'
            elif key == '\x1b[B':
                return 'down'
            else:
                # Just ESC
                return 'escape'
        elif ord(key) == 13:  # Enter key
            return 'enter'
        else:
            char = key.lower()
            if char == 'q':
                return 'q'
            else:
                return char
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


# Main function that detects platform and uses appropriate implementation
def get_key():
    """
    Get a single keypress from the user without requiring Enter.
    This function automatically detects the platform and uses the appropriate method.

    Returns:
        str: The key pressed ('up', 'down', 'enter', 'q', 'escape', etc.)
    """
    if sys.platform == 'win32':
        return get_key_windows()
    else:
        return get_key_unix()