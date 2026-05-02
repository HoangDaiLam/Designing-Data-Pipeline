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

    def __init__(self):

        database.initialize_database()

        self.root = tk.Tk()
        self.root.withdraw()  

        self._main_window: MainWindow | None = None

        self._show_login()

    def _show_login(self):

        # Show the root window (which hosts the login UI)
        self.root.deiconify()

        # Instantiate the login window, providing our login-success callback
        self._login_window = LoginWindow(
            root=self.root,
            on_login_success=self._on_login_success
        )

    def _on_login_success(self, user):

        # Hide the login root window
        self._login_window.hide()

        # Open the main task window
        self._main_window = MainWindow(
            parent_window=self.root,
            user=user,
            on_logout=self._on_logout
        )

    def _on_logout(self):

        self._main_window = None
        self._show_login()

    def run(self):

        self.root.mainloop()



if __name__ == "__main__":
    app = TasklistApp()
    app.run()