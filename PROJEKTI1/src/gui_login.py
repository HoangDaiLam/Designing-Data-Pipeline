"""
gui_login.py
------------
Provides the Login and Registration windows for the Tasklist Application.

Classes:
  - LoginWindow   : The initial Tkinter login form.
  - RegisterWindow: A pop-up window for creating a new account.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import auth


class RegisterWindow(tk.Toplevel):
    """
    A modal pop-up window that allows a new user to register an account.
    Inherits from tk.Toplevel so it appears above the login window.
    """

    def __init__(self, parent):
        """
        Initialises the registration window.

        Args:
            parent: The parent Tkinter widget (LoginWindow).
        """
        super().__init__(parent)
        self.parent = parent
        self.title("Create Account")
        self.resizable(False, False)
        self.grab_set()  # Make the window modal
        self._center_window(360, 280)
        self._build_ui()

    def _center_window(self, width: int, height: int):
        """Centers this window on the screen."""
        self.update_idletasks()
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.geometry(f"{width}x{height}+{x}+{y}")

    def _build_ui(self):
        """Constructs all widgets for the registration form."""
        # ── Title ──────────────────────────────────────────
        title_label = tk.Label(
            self, text="Create New Account",
            font=("Helvetica", 14, "bold"),
            pady=12
        )
        title_label.pack(fill=tk.X)

        # ── Form frame ─────────────────────────────────────
        form_frame = tk.Frame(self, padx=30)
        form_frame.pack(fill=tk.BOTH, expand=True)

        # Username
        tk.Label(form_frame, text="Username:", anchor="w").grid(
            row=0, column=0, sticky="w", pady=6
        )
        self.username_var = tk.StringVar()
        username_entry = ttk.Entry(form_frame, textvariable=self.username_var, width=26)
        username_entry.grid(row=0, column=1, padx=8, pady=6)
        username_entry.focus_set()

        # Password
        tk.Label(form_frame, text="Password:", anchor="w").grid(
            row=1, column=0, sticky="w", pady=6
        )
        self.password_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.password_var, show="*", width=26).grid(
            row=1, column=1, padx=8, pady=6
        )

        # Confirm Password
        tk.Label(form_frame, text="Confirm Password:", anchor="w").grid(
            row=2, column=0, sticky="w", pady=6
        )
        self.confirm_password_var = tk.StringVar()
        ttk.Entry(
            form_frame, textvariable=self.confirm_password_var, show="*", width=26
        ).grid(row=2, column=1, padx=8, pady=6)

        # ── Buttons ────────────────────────────────────────
        btn_frame = tk.Frame(self, pady=10)
        btn_frame.pack()

        ttk.Button(btn_frame, text="Register", command=self._on_register, width=14).pack(
            side=tk.LEFT, padx=6
        )
        ttk.Button(btn_frame, text="Cancel", command=self.destroy, width=14).pack(
            side=tk.LEFT, padx=6
        )

        # Allow Enter key to submit
        self.bind("<Return>", lambda event: self._on_register())

    def _on_register(self):
        """
        Validates inputs and calls auth.register_user().
        Shows a success message and closes the window on success,
        or an error messagebox on failure.
        """
        username = self.username_var.get()
        password = self.password_var.get()
        confirm  = self.confirm_password_var.get()

        # Local validation: passwords must match
        if password != confirm:
            messagebox.showerror(
                "Password Mismatch",
                "The passwords you entered do not match.",
                parent=self
            )
            return

        # Delegate to auth module
        success, message = auth.register_user(username, password)

        if success:
            messagebox.showinfo("Registration Successful", message, parent=self)
            self.destroy()  # Close registration window
        else:
            messagebox.showerror("Registration Failed", message, parent=self)


class LoginWindow:
    """
    The main login window displayed when the application starts.
    On successful authentication it hands control to the callback
    provided by app.py, which opens the main task window.
    """

    def __init__(self, root: tk.Tk, on_login_success):
        """
        Initialises the login window.

        Args:
            root             (tk.Tk): The root Tkinter window.
            on_login_success (callable): Called with the authenticated user
                                         row when login succeeds.
        """
        self.root = root
        self.on_login_success = on_login_success

        self.root.title("Tasklist App – Login")
        self.root.resizable(False, False)
        self._center_window(400, 340)
        self._build_ui()

    def _center_window(self, width: int, height: int):
        """Centers the root window on the screen."""
        self.root.update_idletasks()
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def _build_ui(self):
        """Constructs all widgets for the login form."""
        # ── App header ─────────────────────────────────────
        header = tk.Frame(self.root, bg="#2C3E50", pady=20)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="📋  Tasklist Application",
            font=("Helvetica", 18, "bold"),
            bg="#2C3E50",
            fg="white"
        ).pack()

        tk.Label(
            header,
            text="Manage your tasks efficiently",
            font=("Helvetica", 10),
            bg="#2C3E50",
            fg="#BDC3C7"
        ).pack()

        # ── Form ───────────────────────────────────────────
        form_frame = tk.Frame(self.root, padx=40, pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True)

        # Username row
        tk.Label(form_frame, text="Username:", font=("Helvetica", 11)).grid(
            row=0, column=0, sticky="w", pady=8
        )
        self.username_var = tk.StringVar()
        username_entry = ttk.Entry(form_frame, textvariable=self.username_var, width=24)
        username_entry.grid(row=0, column=1, padx=10, pady=8)
        username_entry.focus_set()

        # Password row
        tk.Label(form_frame, text="Password:", font=("Helvetica", 11)).grid(
            row=1, column=0, sticky="w", pady=8
        )
        self.password_var = tk.StringVar()
        ttk.Entry(
            form_frame, textvariable=self.password_var, show="*", width=24
        ).grid(row=1, column=1, padx=10, pady=8)

        # ── Action buttons ─────────────────────────────────
        btn_frame = tk.Frame(self.root, pady=6)
        btn_frame.pack()

        ttk.Button(
            btn_frame, text="Login", command=self._on_login, width=14
        ).pack(side=tk.LEFT, padx=8)

        ttk.Button(
            btn_frame, text="Register", command=self._on_open_register, width=14
        ).pack(side=tk.LEFT, padx=8)

        # Status / hint label
        self.status_label = tk.Label(
            self.root, text="", fg="red", font=("Helvetica", 9)
        )
        self.status_label.pack(pady=4)

        # Allow Enter key to submit login
        self.root.bind("<Return>", lambda event: self._on_login())

    def _on_login(self):
        """
        Reads the form fields and delegates authentication to auth.login_user().
        Calls on_login_success(user) on a valid login, or shows an error.
        """
        username = self.username_var.get()
        password = self.password_var.get()

        user, error_message = auth.login_user(username, password)

        if user is not None:
            # Clear the password field for security
            self.password_var.set("")
            self.status_label.config(text="")
            # Hand control over to the application controller
            self.on_login_success(user)
        else:
            self.status_label.config(text=error_message)
            messagebox.showerror("Login Failed", error_message, parent=self.root)

    def _on_open_register(self):
        """Opens the registration pop-up window."""
        RegisterWindow(self.root)

    def show(self):
        """Makes the login window visible (used after hiding for logout)."""
        self.root.deiconify()

    def hide(self):
        """Hides the login window while the main task window is open."""
        self.root.withdraw()