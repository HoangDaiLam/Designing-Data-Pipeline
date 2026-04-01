"""
gui_main.py
-----------
Provides the main application window displayed after a successful login.

Features:
  - Displays the logged-in user's task list in a Treeview table.
  - Buttons: Add Task, Edit Task, Delete Task, Logout.
  - Pop-up dialogs for adding and editing tasks.
  - Status bar showing the current user.

Classes:
  - TaskFormWindow : Reusable pop-up for creating / editing a task.
  - MainWindow     : The primary task management window.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import database

# Valid task status options (used in dropdowns)
TASK_STATUSES = ["Pending", "In Progress", "Completed"]

# Treeview column definitions: (column_id, heading_text, width, anchor)
COLUMNS = [
    ("id",          "ID",          45,  "center"),
    ("title",       "Title",       200, "w"),
    ("description", "Description", 280, "w"),
    ("status",      "Status",      100, "center"),
    ("created_at",  "Created At",  140, "center"),
]


class TaskFormWindow(tk.Toplevel):
    """
    A modal pop-up dialog used for both adding a new task and editing
    an existing one.  When editing, the fields are pre-populated with
    the task's current values.
    """

    def __init__(self, parent, user_id: int, on_save, task=None):
        """
        Initialises the task form window.

        Args:
            parent   : The parent Tkinter widget (MainWindow's Toplevel).
            user_id  (int): The logged-in user's primary key.
            on_save  (callable): Called with no arguments after a successful
                                 save; used to refresh the task list.
            task     (sqlite3.Row | None): If provided the form operates in
                                           "edit" mode; otherwise "add" mode.
        """
        super().__init__(parent)
        self.user_id   = user_id
        self.on_save   = on_save
        self.task      = task           # None → add mode;  Row → edit mode
        self.edit_mode = task is not None

        self.title("Edit Task" if self.edit_mode else "Add New Task")
        self.resizable(False, False)
        self.grab_set()  # Modal
        self._center_window(460, 360)
        self._build_ui()

        # Pre-fill fields when editing
        if self.edit_mode:
            self._populate_fields()

    def _center_window(self, width: int, height: int):
        """Centers this window on the screen."""
        self.update_idletasks()
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.geometry(f"{width}x{height}+{x}+{y}")

    def _build_ui(self):
        """Constructs all widgets for the task form."""
        mode_label_text = "Edit Task" if self.edit_mode else "Add New Task"

        # ── Header bar ─────────────────────────────────────
        header = tk.Frame(self, bg="#2980B9", pady=10)
        header.pack(fill=tk.X)
        tk.Label(
            header, text=mode_label_text,
            font=("Helvetica", 13, "bold"),
            bg="#2980B9", fg="white"
        ).pack()

        # ── Form body ──────────────────────────────────────
        form = tk.Frame(self, padx=30, pady=15)
        form.pack(fill=tk.BOTH, expand=True)

        # Title field
        tk.Label(form, text="Title *", font=("Helvetica", 10, "bold"), anchor="w").grid(
            row=0, column=0, sticky="w", pady=(0, 4)
        )
        self.title_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.title_var, width=40).grid(
            row=1, column=0, sticky="ew", pady=(0, 12)
        )

        # Description field (multi-line Text widget)
        tk.Label(form, text="Description", font=("Helvetica", 10, "bold"), anchor="w").grid(
            row=2, column=0, sticky="w", pady=(0, 4)
        )
        desc_frame = tk.Frame(form)
        desc_frame.grid(row=3, column=0, sticky="ew", pady=(0, 12))

        self.description_text = tk.Text(desc_frame, width=38, height=5, wrap=tk.WORD)
        desc_scrollbar = ttk.Scrollbar(
            desc_frame, orient=tk.VERTICAL, command=self.description_text.yview
        )
        self.description_text.configure(yscrollcommand=desc_scrollbar.set)
        self.description_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        desc_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Status dropdown
        tk.Label(form, text="Status *", font=("Helvetica", 10, "bold"), anchor="w").grid(
            row=4, column=0, sticky="w", pady=(0, 4)
        )
        self.status_var = tk.StringVar(value=TASK_STATUSES[0])
        status_dropdown = ttk.Combobox(
            form,
            textvariable=self.status_var,
            values=TASK_STATUSES,
            state="readonly",
            width=20
        )
        status_dropdown.grid(row=5, column=0, sticky="w", pady=(0, 12))

        form.columnconfigure(0, weight=1)

        # ── Buttons ────────────────────────────────────────
        btn_frame = tk.Frame(self, pady=10)
        btn_frame.pack()

        save_text = "Update Task" if self.edit_mode else "Add Task"
        ttk.Button(
            btn_frame, text=save_text, command=self._on_save, width=16
        ).pack(side=tk.LEFT, padx=8)
        ttk.Button(
            btn_frame, text="Cancel", command=self.destroy, width=16
        ).pack(side=tk.LEFT, padx=8)

        # Allow Enter to submit (only when description Text widget is not focused)
        self.bind("<Control-Return>", lambda event: self._on_save())

    def _populate_fields(self):
        """Pre-fills the form with the existing task's data (edit mode)."""
        self.title_var.set(self.task["title"])
        self.description_text.insert("1.0", self.task["description"] or "")
        self.status_var.set(self.task["status"])

    def _on_save(self):
        """
        Validates form inputs, then either creates a new task or updates
        the existing one via the database module.
        """
        title       = self.title_var.get().strip()
        description = self.description_text.get("1.0", tk.END).strip()
        status      = self.status_var.get()

        # Validate required fields
        if not title:
            messagebox.showerror("Validation Error", "Task title is required.", parent=self)
            return
        if len(title) > 120:
            messagebox.showerror(
                "Validation Error", "Title must be 120 characters or fewer.", parent=self
            )
            return

        if self.edit_mode:
            # Update existing task
            success = database.update_task(self.task["id"], title, description, status)
            action_label = "updated"
        else:
            # Create new task
            success = database.create_task(self.user_id, title, description, status)
            action_label = "added"

        if success:
            messagebox.showinfo(
                "Success", f"Task '{title}' has been {action_label}.", parent=self
            )
            self.on_save()   # Refresh the task list in MainWindow
            self.destroy()
        else:
            messagebox.showerror(
                "Error", "An error occurred while saving the task.", parent=self
            )


class MainWindow:
    """
    The primary window shown after the user logs in.
    Displays the user's task list and provides Add / Edit / Delete / Logout actions.
    """

    def __init__(self, parent_window: tk.Tk, user, on_logout):
        """
        Initialises the main window as a Toplevel over the hidden login window.

        Args:
            parent_window (tk.Tk): The root window (login is hidden on this).
            user          : sqlite3.Row representing the logged-in user.
            on_logout     (callable): Called when the user clicks Logout.
        """
        self.parent_window = parent_window
        self.user          = user
        self.on_logout     = on_logout

        # Build a Toplevel so the login root stays alive but hidden
        self.window = tk.Toplevel(parent_window)
        self.window.title(f"Tasklist - {user['username']}")
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)
        self._center_window(820, 560)
        self._build_ui()
        self.refresh_task_list()

    def _center_window(self, width: int, height: int):
        """Centers the main window on the screen."""
        self.window.update_idletasks()
        screen_w = self.window.winfo_screenwidth()
        screen_h = self.window.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def _build_ui(self):
        """Constructs all widgets for the main task management window."""
        # ── Top header ─────────────────────────────────────
        header = tk.Frame(self.window, bg="#2C3E50", pady=12)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="Tasklist Application",
            font=("Helvetica", 16, "bold"),
            bg="#2C3E50", fg="white"
        ).pack(side=tk.LEFT, padx=20)

        tk.Label(
            header,
            text=f"{self.user['username']}",
            font=("Helvetica", 11),
            bg="#2C3E50", fg="#BDC3C7"
        ).pack(side=tk.RIGHT, padx=20)

        # ── Toolbar ────────────────────────────────────────
        toolbar = tk.Frame(self.window, pady=8, padx=10)
        toolbar.pack(fill=tk.X)

        ttk.Button(
            toolbar, text="Add Task",
            command=self._on_add_task, width=14
        ).pack(side=tk.LEFT, padx=4)

        ttk.Button(
            toolbar, text="Edit Task",
            command=self._on_edit_task, width=14
        ).pack(side=tk.LEFT, padx=4)

        ttk.Button(
            toolbar, text="Delete Task",
            command=self._on_delete_task, width=14
        ).pack(side=tk.LEFT, padx=4)

        ttk.Button(
            toolbar, text="Refresh",
            command=self.refresh_task_list, width=10
        ).pack(side=tk.LEFT, padx=4)

        ttk.Button(
            toolbar, text="Logout",
            command=self._on_logout, width=10
        ).pack(side=tk.RIGHT, padx=4)

        # ── Task filter / search bar ────────────────────────
        filter_frame = tk.Frame(self.window, padx=10, pady=4)
        filter_frame.pack(fill=tk.X)

        tk.Label(filter_frame, text="Filter by Status:").pack(side=tk.LEFT, padx=(0, 6))
        self.filter_var = tk.StringVar(value="All")
        status_options = ["All"] + TASK_STATUSES
        filter_combo = ttk.Combobox(
            filter_frame, textvariable=self.filter_var,
            values=status_options, state="readonly", width=14
        )
        filter_combo.pack(side=tk.LEFT)
        filter_combo.bind("<<ComboboxSelected>>", lambda _: self.refresh_task_list())

        tk.Label(filter_frame, text="  Search Title:").pack(side=tk.LEFT, padx=(12, 4))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(filter_frame, textvariable=self.search_var, width=22)
        search_entry.pack(side=tk.LEFT)
        search_entry.bind("<KeyRelease>", lambda _: self.refresh_task_list())

        # ── Treeview (task table) ──────────────────────────
        tree_frame = tk.Frame(self.window, padx=10, pady=6)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        column_ids = [col[0] for col in COLUMNS]
        self.tree = ttk.Treeview(
            tree_frame, columns=column_ids, show="headings", selectmode="browse"
        )

        # Configure columns and headings
        for col_id, heading, width, anchor in COLUMNS:
            self.tree.heading(col_id, text=heading,
                              command=lambda c=col_id: self._sort_column(c))
            self.tree.column(col_id, width=width, anchor=anchor, minwidth=40)

        # Tag colours for different statuses
        self.tree.tag_configure("Pending",     background="#FFF9C4")  # pale yellow
        self.tree.tag_configure("In Progress", background="#BBDEFB")  # pale blue
        self.tree.tag_configure("Completed",   background="#C8E6C9")  # pale green

        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL,   command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)

        # Double-click to open edit dialog
        self.tree.bind("<Double-1>", lambda _: self._on_edit_task())

        # ── Status bar ─────────────────────────────────────
        self.status_bar = tk.Label(
            self.window, text="", bd=1, relief=tk.SUNKEN, anchor=tk.W,
            font=("Helvetica", 9), padx=6, pady=3
        )
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)

        # Sort state tracker
        self._sort_reverse = {}

    # ──────────────────────────────────────────────
    #  TASK LIST DISPLAY
    # ──────────────────────────────────────────────

    def refresh_task_list(self):
        """
        Fetches all tasks for the current user from the database,
        applies any active filter / search, then re-populates the Treeview.
        """
        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        tasks = database.get_tasks_for_user(self.user["id"])

        # Apply status filter
        filter_status = self.filter_var.get()
        if filter_status != "All":
            tasks = [t for t in tasks if t["status"] == filter_status]

        # Apply title search (case-insensitive substring match)
        search_term = self.search_var.get().strip().lower()
        if search_term:
            tasks = [t for t in tasks if search_term in t["title"].lower()]

        # Insert rows into the Treeview
        for task in tasks:
            self.tree.insert(
                "", tk.END,
                iid=str(task["id"]),
                values=(
                    task["id"],
                    task["title"],
                    task["description"] or "",
                    task["status"],
                    task["created_at"],
                ),
                tags=(task["status"],)
            )

        # Update status bar with counts
        total = len(tasks)
        self.status_bar.config(
            text=f"  {total} task(s) shown   |   "
                 f"User: {self.user['username']}   |   "
                 f"Filter: {filter_status}"
        )

    def _get_selected_task_id(self) -> int | None:
        """
        Returns the primary key (int) of the selected Treeview row,
        or None if no row is selected.
        """
        selection = self.tree.selection()
        if not selection:
            return None
        return int(selection[0])

    # ──────────────────────────────────────────────
    #  BUTTON HANDLERS
    # ──────────────────────────────────────────────

    def _on_add_task(self):
        """Opens the TaskFormWindow in 'add' mode."""
        TaskFormWindow(
            parent=self.window,
            user_id=self.user["id"],
            on_save=self.refresh_task_list
        )

    def _on_edit_task(self):
        """
        Opens the TaskFormWindow in 'edit' mode for the selected task.
        Shows a warning if no task is selected.
        """
        task_id = self._get_selected_task_id()
        if task_id is None:
            messagebox.showwarning(
                "No Selection", "Please select a task to edit.", parent=self.window
            )
            return

        task = database.get_task_by_id(task_id)
        if task is None:
            messagebox.showerror(
                "Error", "Could not retrieve the selected task.", parent=self.window
            )
            return

        TaskFormWindow(
            parent=self.window,
            user_id=self.user["id"],
            on_save=self.refresh_task_list,
            task=task
        )

    def _on_delete_task(self):
        """
        Prompts the user to confirm, then deletes the selected task.
        Shows warnings if nothing is selected.
        """
        task_id = self._get_selected_task_id()
        if task_id is None:
            messagebox.showwarning(
                "No Selection", "Please select a task to delete.", parent=self.window
            )
            return

        task = database.get_task_by_id(task_id)
        if task is None:
            messagebox.showerror(
                "Error", "Could not find the selected task.", parent=self.window
            )
            return

        # Confirmation dialog
        confirmed = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete the task:\n\n'{task['title']}'?\n\n"
            "This action cannot be undone.",
            parent=self.window
        )
        if not confirmed:
            return

        success = database.delete_task(task_id)
        if success:
            self.refresh_task_list()
            messagebox.showinfo(
                "Deleted", f"Task '{task['title']}' has been deleted.", parent=self.window
            )
        else:
            messagebox.showerror(
                "Error", "Failed to delete the task.", parent=self.window
            )

    def _on_logout(self):
        """
        Asks for confirmation then triggers the logout callback,
        which shows the login window again.
        """
        confirmed = messagebox.askyesno(
            "Logout",
            f"Are you sure you want to log out, {self.user['username']}?",
            parent=self.window
        )
        if confirmed:
            self.window.destroy()
            self.on_logout()

    def _on_close(self):
        """Called when the window's 'X' button is clicked; treats it as logout."""
        self._on_logout()

    # ──────────────────────────────────────────────
    #  SORTING
    # ──────────────────────────────────────────────

    def _sort_column(self, column_id: str):
        """
        Sorts the Treeview rows by the clicked column heading.
        Toggles between ascending and descending on repeated clicks.

        Args:
            column_id (str): The column identifier string.
        """
        # Collect current rows as (value, row_id) pairs
        rows = [
            (self.tree.set(child, column_id), child)
            for child in self.tree.get_children("")
        ]

        # Toggle sort direction
        reverse = self._sort_reverse.get(column_id, False)
        rows.sort(key=lambda t: t[0].lower() if isinstance(t[0], str) else t[0],
                  reverse=reverse)
        self._sort_reverse[column_id] = not reverse

        # Re-insert in sorted order
        for index, (_, row_id) in enumerate(rows):
            self.tree.move(row_id, "", index)