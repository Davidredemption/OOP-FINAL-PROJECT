import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry


class TaskAdderPage(tk.Frame):
    def __init__(self, parent):

        super().__init__(parent, bg="white")

        # --- HEADER SECTION ---
        self.header_frame = tk.Frame(self, bg="white")
        self.header_frame.pack(fill="x", anchor="w", pady=(10, 20))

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

        # Border box
        self.content_box = tk.LabelFrame(
            self,
            bg="white",
            bd=1,
            relief="solid",
            padx=40,
            pady=30
        )
        self.content_box.pack(fill="both", expand=True)
        self.content_box.columnconfigure(1, weight=1)

        # Proportional row scaling matrix
        for i in range(5):
            self.content_box.rowconfigure(i, weight=1)

        lbl_opts = {"font": ("Times New Roman", 11, "bold"), "bg": "white", "fg": "black"}

        # 1. Task Title
        tk.Label(self.content_box, text="Task Title *", **lbl_opts).grid(row=0, column=0, sticky="w", pady=12)
        self.title_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.title_entry.grid(row=0, column=1, sticky="ew", pady=12, padx=(40, 0))

        # 2. Subject / Course
        tk.Label(self.content_box, text="Subject / Course *", **lbl_opts).grid(row=1, column=0, sticky="w", pady=12)
        self.subject_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.subject_entry.grid(row=1, column=1, sticky="ew", pady=12, padx=(40, 0))

        # 3. Deadline (Dropdown Calendar Selector)
        tk.Label(self.content_box, text="Deadline *", **lbl_opts).grid(row=2, column=0, sticky="w", pady=12)
        self.deadline_picker = DateEntry(
            self.content_box,
            font=("Times New Roman", 11),
            width=12,
            background="maroon",
            foreground="white",
            borderwidth=1,
            date_pattern="yyyy-mm-dd",
            state="readonly"
        )
        self.deadline_picker.grid(row=2, column=1, sticky="ew", pady=12, padx=(40, 0))

        # 4. Reminder Period
        tk.Label(self.content_box, text="Reminder Period", **lbl_opts).grid(row=3, column=0, sticky="w", pady=12)

        style = ttk.Style()
        style.configure("Custom.TCombobox", font=("Times New Roman", 11))
        reminder_options = ["At Deadline", "1 Hour Before", "1 Day Before", "1 Week Before"]
        self.reminder_combobox = ttk.Combobox(
            self.content_box, values=reminder_options, state="readonly", style="Custom.TCombobox"
        )
        self.reminder_combobox.grid(row=3, column=1, sticky="ew", pady=12, padx=(40, 0))
        self.reminder_combobox.set("1 Day Before")

        # 5. Additional Notes
        tk.Label(self.content_box, text="Additional Notes (optional)", **lbl_opts).grid(row=4, column=0, sticky="nw",
                                                                                        pady=12)
        self.notes_text = tk.Text(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid", height=4)
        self.notes_text.grid(row=4, column=1, sticky="ew", pady=12, padx=(40, 0))

        # --- LOWER ACTION BAR BLOCK (CRUD Buttons) ---
        self.action_bar = tk.Frame(self, bg="white")
        self.action_bar.pack(fill="x", pady=(20, 0))

        # Left Side Utilities: Subtle CRUD options
        self.utility_frame = tk.Frame(self.action_bar, bg="white")
        self.utility_frame.pack(side="left")

        util_btn_opts = {
            "font": ("Times New Roman", 10, "bold"), "bg": "white", "fg": "maroon",
            "activebackground": "#f5f5f5", "activeforeground": "darkred",
            "bd": 1, "relief": "solid", "padx": 10, "pady": 4, "cursor": "hand2"
        }

        self.update_btn = tk.Button(self.utility_frame, text="🔄 Update Selected", **util_btn_opts)
        self.update_btn.pack(side="left", padx=(0, 10))

        self.delete_btn = tk.Button(self.utility_frame, text="❌ Delete Selected", **util_btn_opts)
        self.delete_btn.pack(side="left", padx=(0, 10))

        self.clear_btn = tk.Button(self.utility_frame, text="🧹 Clear", command=self.clear_form, **util_btn_opts)
        self.clear_btn.pack(side="left")

        # Right Side: Primary Save action
        self.save_btn = tk.Button(
            self.action_bar,
            text="Save Assignment",
            font=("Times New Roman", 12, "bold"),
            bg="maroon", fg="white", activebackground="darkred", activeforeground="white",
            bd=0, padx=25, pady=8, cursor="hand2"
        )
        self.save_btn.pack(side="right")

    # --- Component Data Hooks ---
    def clear_form(self):
        """Resets fields back to default form state."""
        self.title_entry.delete(0, tk.END)
        self.subject_entry.delete(0, tk.END)
        self.deadline_picker.set_date(self.deadline_picker.get_date())
        self.reminder_combobox.set("1 Day Before")
        self.notes_text.delete("1.0", tk.END)

    def get_data(self):
        """Extracts structured values from layout fields for easy backend handling."""
        return {
            "title": self.title_entry.get().strip(),
            "subject": self.subject_entry.get().strip(),
            "deadline": self.deadline_picker.get_date().strftime('%Y-%m-%d'),
            "reminder_type": self.reminder_combobox.get(),
            "notes": self.notes_text.get("1.0", tk.END).strip()
        }