"""
app.py
------
Application controller for the Tasklist Application.

Responsibilities:
  - Bootstraps the database on first run.
  - Creates the root Tkinter window.
  - Wires up the LoginWindow and MainWindow, handling transitions
    between them (login → main → logout → login).
  - Acts as the single entry point when run directly.

Usage:
    python app.py
"""

import sys
import os
import tkinter as tk

# Ensure the src directory is on the Python path when running app.py directly
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

import database
from gui_login import LoginWindow
from gui_main import MainWindow


class TasklistApp:
    """
    Central application controller.

    Manages the lifecycle of the login and main windows and ensures
    that only the appropriate window is visible at any given time.
    """

    def __init__(self):
        """
        Initialises the application:
          1. Ensures the database (and tables) exist.
          2. Creates the root Tkinter window.
          3. Displays the login window.
        """
        # Step 1: Bootstrap database
        database.initialize_database()

        # Step 2: Create the invisible root window (acts as the persistent
        #         Tkinter event loop anchor; the login window is drawn on it)
        self.root = tk.Tk()
        self.root.withdraw()  # Hide until the login window is set up

        # Reference to the currently open main window (if any)
        self._main_window: MainWindow | None = None

        # Step 3: Show the login window
        self._show_login()

    def _show_login(self):
        """
        Creates and displays the LoginWindow.
        This is called both at startup and after a logout.
        """
        # Show the root window (which hosts the login UI)
        self.root.deiconify()

        # Instantiate the login window, providing our login-success callback
        self._login_window = LoginWindow(
            root=self.root,
            on_login_success=self._on_login_success
        )

    def _on_login_success(self, user):
        """
        Callback invoked by LoginWindow after a valid login.

        Hides the login window and opens the main task window.

        Args:
            user (sqlite3.Row): The authenticated user record.
        """
        # Hide the login root window
        self._login_window.hide()

        # Open the main task window
        self._main_window = MainWindow(
            parent_window=self.root,
            user=user,
            on_logout=self._on_logout
        )

    def _on_logout(self):
        """
        Callback invoked by MainWindow when the user logs out.

        Cleans up the main window reference and returns to the login screen.
        """
        self._main_window = None
        self._show_login()

    def run(self):
        """
        Starts the Tkinter event loop.  This call blocks until the
        application window is closed.
        """
        self.root.mainloop()


# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = TasklistApp()
    app.run()