# Research for Todo App v2.0 - Interactive Arrow-Key Menu

## Decision: Cross-Platform Keyboard Input Handling
**Rationale**: Need to handle arrow keys, Enter, Q, and Esc across different operating systems (Windows, macOS, Linux).
**Alternatives considered**:
- Using `keyboard` library (requires external dependency, violates constitution)
- Using `pynput` library (requires external dependency, violates constitution)
- Using built-in `msvcrt` on Windows and `termios`/`tty` on Unix systems (satisfies constitution)

## Decision: Menu Display and Navigation
**Rationale**: Implement custom menu system with visual highlighting of selected option using standard Python libraries.
**Alternatives considered**:
- Using `curses` library (not available on all platforms, especially Windows)
- Using `blessed` library (external dependency, violates constitution)
- Custom implementation using ANSI escape codes where supported (satisfies constitution)

## Decision: Input Event Loop
**Rationale**: Create event loop that can capture keyboard events in real-time without requiring Enter press.
**Alternatives considered**:
- Standard input() function (requires Enter, not suitable for arrow keys)
- Using `getch` approach (satisfies real-time input requirement)

## Decision: Reuse of Existing Classes
**Rationale**: Reuse Task and TodoManager classes from v1 to maintain consistency and reduce implementation effort.
**Alternatives considered**:
- Rewriting data models (unnecessary duplication of effort)
- Inheriting from v1 classes (unnecessary complexity)

## Decision: Screen Clearing and Formatting
**Rationale**: Use platform-appropriate methods to clear screen and format output for better user experience.
**Alternatives considered**:
- Using external libraries like `colorama` (violates constitution)
- Using system-specific commands via os.system() (satisfies constitution)