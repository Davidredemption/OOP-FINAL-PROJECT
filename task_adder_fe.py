import database
import tkinter as tk
from datetime import datetime, date
from tkinter import ttk, messagebox

class TaskAdderPage(tk.Frame):
    def __init__(self, parent, db_connection = None, dashboard = None):
        # Initializes this page frame as a flexible container
        super().__init__(parent, bg="white")
        if db_connection is None:
            db_connection = database.get_connection()

        self.db = db_connection
        self.cursor = self.db.cursor()
        self.dashboard = dashboard

        # --- MASTER MARGIN CONTAINER ---
        # This keeps the page itself fully modular, but adds the needed outer padding space internally
        self.wrapper = tk.Frame(self, bg="white")
        self.wrapper.pack(fill="both", expand=True, padx=40, pady=30)

        # --- HEADER SECTION ---
        self.header_frame = tk.Frame(self.wrapper, bg="white")
        self.header_frame.pack(fill="x", anchor="w", pady=(0, 10))

        tk.Label(
            self.header_frame,
            text="+ Add New Assignment",
            font=("Times New Roman", 24, "bold"),
            bg="white",
            fg="maroon"
        ).pack(anchor="w")

        tk.Label(
            self.header_frame,
            text="Fill out the required project fields down below.",
            font=("Times New Roman", 11, "italic"),
            bg="white",
            fg="black"
        ).pack(anchor="w", pady=(5, 0))

        # --- CENTRAL INNER PANEL (The Bordered Box) ---
        self.content_box = tk.LabelFrame(
            self.wrapper,
            bg="white",
            bd=1,
            relief="solid",
            padx=40,
            pady=30)
        self.content_box.pack(fill="both", expand=True, pady=10)

        # COLUMN WEIGHTS: Enables responsive horizontal stretching
        self.content_box.columnconfigure(1, weight=1)

        # ROW WEIGHTS: Distributes space evenly so fields don't compress vertically
        for i in range(5):
            self.content_box.rowconfigure(i, weight=1)

        lbl_opts = {"font": ("Times New Roman", 11, "bold"), "bg": "white", "fg": "#334155"}

        # 1. Task Title
        tk.Label(self.content_box, text="Task Title *", **lbl_opts).grid(row=0, column=0, sticky="w", pady=10)
        self.title_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.title_entry.grid(row=0, column=1, sticky="ew", pady=10, padx=(40, 0))

        # 2. Subject / Course
        tk.Label(self.content_box, text="Subject / Course *", **lbl_opts).grid(row=1, column=0, sticky="w", pady=10)
        self.subject_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.subject_entry.grid(row=1, column=1, sticky="ew", pady=10, padx=(40, 0))

        # 3. Deadline (With Focus Placeholder triggers)
        tk.Label(self.content_box, text="Deadline (YYYY-MM-DD) *", **lbl_opts).grid(row=2, column=0, sticky="w",
                                                                                    pady=10)
        self.deadline_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.deadline_entry.grid(row=2, column=1, sticky="ew", pady=10, padx=(40, 0))

        self.deadline_entry.insert(0, "YYYY-MM-DD")
        self.deadline_entry.config(fg="gray")
        self.deadline_entry.bind("<FocusIn>", lambda e: self._clear_placeholder())
        self.deadline_entry.bind("<FocusOut>", lambda e: self._add_placeholder())

        # 4. Reminder Period
        tk.Label(self.content_box, text="Reminder Period", **lbl_opts).grid(row=3, column=0, sticky="w", pady=10)

        style = ttk.Style()
        style.configure("Custom.TCombobox", font=("Times New Roman", 11))
        reminder_options = ["None", "1 Day Before", "2 Days Before", "1 Week Before"]
        self.reminder_combobox = ttk.Combobox(
            self.content_box, values=reminder_options, state="readonly", style="Custom.TCombobox")
        self.reminder_combobox.grid(row=3, column=1, sticky="ew", pady=10, padx=(40, 0))
        self.reminder_combobox.set("1 Day Before")

        # 5. Additional Notes
        tk.Label(self.content_box, text="Additional Notes (optional)", **lbl_opts).grid(row=4, column=0, sticky="nw", pady=10)
        self.notes_text = tk.Text(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid", height=4)
        self.notes_text.grid(row=4, column=1, sticky="ew", pady=10, padx=(40, 0))

        # --- LOWER ACTION BAR BLOCK ---
        self.action_bar = tk.Frame(self.wrapper, bg="white")
        self.action_bar.pack(fill="x", pady=(20, 0))

        # Left Side: Clear utility control
        self.clear_btn = tk.Button(
            self.action_bar,
            text="🧹 Clear Form",
            font=("Times New Roman", 10, "bold"),
            bg="white",
            fg="maroon",
            activebackground="#f5f5f5",
            activeforeground="darkred",
            bd=1,
            relief="solid",
            padx=15,
            pady=6,
            cursor="hand2",
            command=self.clear_form)
        self.clear_btn.pack(side="left")

        # Right Side: Save action control
        self.save_btn = tk.Button(
            self.action_bar,
            text="Save Assignment",
            font=("Times New Roman", 11, "bold"),
            bg="maroon",
            fg="white",
            activebackground="darkred",
            activeforeground="white",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.save_assignments)
        self.save_btn.pack(side="right")

    # --- Updates Database ---
    def save_assignments(self) -> None:
        data: dict | None = self.get_data()
        if data is None:
            return
        try:
            self.cursor.execute(
                "INSERT INTO assignments (title, subject, deadline, reminder_type, notes) VALUES (%s, %s, %s, %s, %s)",
                (data["title"], data["subject"], data["deadline"], data["reminder_type"], data["notes"]))
            self.db.commit()

            self.dashboard.load_assignments()
            self.dashboard.load_status()
            self.dashboard.load_upcoming_deadlines()

            messagebox.showinfo("Success", "Assignment saved successfully")
            self.dashboard.check_reminders()
            self.clear_form()
        except Exception as error:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Something went wrong:\n{error}")
            return

    # --- Focus Placeholder Triggers ---
    def _clear_placeholder(self):
        if self.deadline_entry.get() == "YYYY-MM-DD":
            self.deadline_entry.delete(0, "end")
            self.deadline_entry.config(fg="black")

    def _add_placeholder(self):
        if not self.deadline_entry.get():
            self.deadline_entry.insert(0, "YYYY-MM-DD")
            self.deadline_entry.config(fg="gray")

    # --- Component Interface Methods ---
    def clear_form(self):
        """Resets fields back to default empty state."""
        self.title_entry.delete(0, "end")
        self.subject_entry.delete(0, "end")
        self.deadline_entry.delete(0, "end")
        self._add_placeholder()
        self.reminder_combobox.set("1 Day Before")
        self.notes_text.delete("1.0", "end")

    def get_data(self) -> dict | None:
        """Extracts text data safely from entry forms for backend database handling."""
        title: str = self.title_entry.get().strip()
        subject: str = self.subject_entry.get().strip()
        deadline: str = self.deadline_entry.get().strip()
        reminder: str = self.reminder_combobox.get().strip()
        notes: str = self.notes_text.get("1.0", "end").strip()

        if not title or not subject or not deadline or not reminder:
            messagebox.showerror("Error", "Please fill in all required fields")
            return None

        try:
            deadline_val: date = datetime.strptime(deadline, "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Invalid Date", "Deadline must be YYYY-MM-DD format.\nExample: 2026-12-24")
            return None

        return {
            "title": title,
            "subject": subject,
            "deadline": deadline_val,
            "reminder_type": reminder,
            "notes": notes}

    def close_connection(self) -> None:
        try:
            self.cursor.close()
            self.db.close()
        except Exception:
            pass