import tkinter as tk
from tkcalendar import Calendar
from datetime import datetime, date
from database import get_assignments_by_date

class CalendarPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")

        today = date.today()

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
            year=today.year,
            month=today.month,
            day=today.day,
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

    def on_date_select(self,_event):
        selected_date = self.cal.get_date()

        # Convert date for MySQL query
        mysql_date = datetime.strptime(selected_date, "%m/%d/%y").strftime("%Y-%m-%d")

        #  Format date for displaying in the GUI
        pretty_date = datetime.strptime(selected_date,"%m/%d/%y").strftime("%B %d, %Y")

        self.date_label.config(text=f"Selected Date: {pretty_date}")

        # Retrieve assignments from the database
        try:
            assignments = get_assignments_by_date(mysql_date)

        # Show database errors without crashing the program
        except Exception as e:
            self.details_label.config(
                text=f"Database Error:\n{e}"
            )
            return

        # Display assignments for the selected date
        if assignments:
            display_text = ""

            for task in assignments:
                display_text += (
                    f"Title     : {task['title']}\n"
                    f"Subject   : {task['subject']}\n"
                    f"Status    : {task['status']}\n"
                    f"Reminder  : {task['reminder_type']}\n"
                )

                # Display notes if available
                if task["notes"]:
                    display_text += f"Notes     : {task['notes']}\n"

                display_text += "\n" + "_" * 35 + "\n\n"

            self.details_label.config(text=display_text)

         # No assignments found for the selected date
        else:
            self.details_label.config(text="No assignments scheduled for this date.")
