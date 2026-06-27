import tkinter as tk
from tkinter import ttk


class TaskAdderPage(tk.Frame):
    def __init__(self, parent):
        # Initializes this page frame as a sub-component inside a container window
        super().__init__(parent, bg="white")

        # --- HEADER SECTION (Top Left) ---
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

        # --- CENTRAL INPUT CONTAINER PANEL (The Bordered Box) ---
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

        # 3. Deadline (Standard Entry + Ghost Placeholder)
        tk.Label(self.content_box, text="Deadline (YYYY-MM-DD) *", **lbl_opts).grid(row=2, column=0, sticky="w",
                                                                                    pady=12)
        self.deadline_entry = tk.Entry(self.content_box, font=("Times New Roman", 11), bd=1, relief="solid")
        self.deadline_entry.grid(row=2, column=1, sticky="ew", pady=12, padx=(40, 0))

        # Set up placeholder text logic
        self.deadline_entry.insert(0, "YYYY-MM-DD")
        self.deadline_entry.config(fg="gray")
        self.deadline_entry.bind("<FocusIn>", lambda e: self._clear_placeholder())
        self.deadline_entry.bind("<FocusOut>", lambda e: self._add_placeholder())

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

        # --- LOWER ACTION BAR BLOCK ---
        self.action_bar = tk.Frame(self, bg="white")
        self.action_bar.pack(fill="x", pady=(20, 0))

        # Left Side: Minimalist Clear utility button
        self.clear_btn = tk.Button(
            self.action_bar,
            text="🧹 Clear",
            font=("Times New Roman", 10, "bold"),
            bg="white",
            fg="maroon",
            activebackground="#f5f5f5",
            activeforeground="darkred",
            bd=1,
            relief="solid",
            padx=15,
            pady=5,
            cursor="hand2",
            command=self.clear_form
        )
        self.clear_btn.pack(side="left")

        # Right Side: Primary Save action button matching the expected wireframe layout
        self.save_btn = tk.Button(
            self.action_bar,
            text="Save Assignment",
            font=("Times New Roman", 12, "bold"),
            bg="maroon",
            fg="white",
            activebackground="darkred",
            activeforeground="white",
            bd=0,
            padx=25,
            pady=8,
            cursor="hand2"
        )
        self.save_btn.pack(side="right")

    # --- Placeholder Management Logic ---
    def _clear_placeholder(self):
        if self.deadline_entry.get() == "YYYY-MM-DD":
            self.deadline_entry.delete(0, tk.END)
            self.deadline_entry.config(fg="black")

    def _add_placeholder(self):
        if not self.deadline_entry.get():
            self.deadline_entry.insert(0, "YYYY-MM-DD")
            self.deadline_entry.config(fg="gray")

    # --- Component Data Hooks ---
    def clear_form(self):
        """Resets fields back to default form state."""
        self.title_entry.delete(0, tk.END)
        self.subject_entry.delete(0, tk.END)
        self.deadline_entry.delete(0, tk.END)
        self._add_placeholder()
        self.reminder_combobox.set("1 Day Before")
        self.notes_text.delete("1.0", tk.END)

    def get_data(self):
        """Extracts structured values from layout fields for easy backend handling."""
        deadline_val = self.deadline_entry.get().strip()
        if deadline_val == "YYYY-MM-DD":
            deadline_val = ""

        return {
            "title": self.title_entry.get().strip(),
            "subject": self.subject_entry.get().strip(),
            "deadline": deadline_val,
            "reminder_type": self.reminder_combobox.get(),
            "notes": self.notes_text.get("1.0", tk.END).strip()
        }


# ==================== LOCAL SANDBOX TESTING ENGINE ====================
if __name__ == "__main__":
    app = tk.Tk()
    app.title("Assignment Form Verification Sandbox")
    app.geometry("1050x650")
    app.configure(bg="white")
    app.resizable(False, False)

    # Simulates how your leader calls your page frame object cleanly inside their main window
    page = TaskAdderPage(app)
    page.pack(fill="both", expand=True, padx=50, pady=40)

    app.mainloop()