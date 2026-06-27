import tkinter as tk
from tkcalendar import Calendar


class CalendarPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")

        # ==================== CALENDAR WORKSPACE ====================
        calendar_container = tk.Frame(self, bg="white", padx=20, pady=20)
        calendar_container.pack(fill="both", expand=True)

        # Header Title
        module_title = tk.Label(
            calendar_container,
            text="Assignment Calendar System",
            font=("Times New Roman", 20, "bold"),
            bg="white",
            fg="maroon"
        )
        module_title.pack(anchor="w", pady=(0, 20))

        # Calendar Widget
        self.cal = Calendar(
            calendar_container,
            selectmode="day",
            year=2026,
            month=6,
            day=27,
            background="maroon",
            foreground="white",
            headersbackground="maroon",
            headersforeground="white",
            weekendbackground="snow",
            font=("Times New Roman", 12)
        )
        self.cal.pack(fill="both", expand=True, pady=(0, 20))

        # ==================== DEADLINE DISPLAY AREA ====================
        deadline_panel = tk.LabelFrame(
            calendar_container,
            text=" Deadlines for Selected Date ",
            font=("Times New Roman", 12, "bold"),
            bg="white",
            fg="maroon",
            padx=15,
            pady=15
        )
        deadline_panel.pack(fill="x", side="bottom")

        self.date_label = tk.Label(
            deadline_panel,
            text="Tap a date to see your deadlines.",
            font=("Times New Roman", 11, "bold"),
            bg="white",
            fg="black",
            justify="left"
        )
        self.date_label.pack(anchor="w")

        self.details_label = tk.Label(
            deadline_panel,
            text="No date selected yet.",
            font=("Times New Roman", 11, "italic"),
            bg="white",
            fg="gray",
            justify="left"
        )
        self.details_label.pack(anchor="w", pady=(5, 0))

        # Event Binding
        self.cal.bind("<<CalendarSelected>>", self.on_date_select)

    def on_date_select(self, event):
        selected_date = self.cal.get_date()

        self.date_label.config(
            text=f"Selected Date: {selected_date}"
        )

        # Placeholder for backend integration
        self.details_label.config(
            text="No assignments found."
        )