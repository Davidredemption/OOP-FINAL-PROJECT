import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar

app = tk.Tk()
app.title("Smart Assignment Deadline Tracker - Calendar System")
app.geometry("1050x650")
app.resizable(False, False)
app.configure(bg="white")

# ==================== CALENDAR WORKSPACE ====================
calendar_container = tk.Frame(app, bg="white", padx=20, pady=20)
calendar_container.pack(side="right", fill="both", expand=True)

# Header Title para sa Module mo
module_title = tk.Label(
    calendar_container,
    text="Assignment Calendar System",
    font=("Times New Roman", 20, "bold"),
    bg="white",
    fg="maroon"
)
module_title.pack(anchor="w", pady=(0, 20))

# Ang Calendar Widget
cal = Calendar(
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
cal.pack(fill = "both", expand = True, pady=(0, 20))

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

# Dito unang ipapakita ang napiling petsa kapag nag-click
date_label = tk.Label(
    deadline_panel,
    text="Tap a date to see your deadlines.",
    font=("Times New Roman", 11, "bold"),
    bg="white",
    fg="black",
    justify="left"
)
date_label.pack(anchor="w")

# Dito naman lalabas ang detalye o deskripsyon ng assignments
details_label = tk.Label(
    deadline_panel,
    text="No date selected yet.",
    font=("Times New Roman", 11, "italic"),
    bg="white",
    fg="gray",
    justify="left"
)


# ==================== BACKEND INTEGRATION (SAMPLE LANG) ====================
def on_date_select(event):
    # 1. Kukunin ang petsang kinlick ng user mula sa kalendaryo
    selected_date = cal.get_date()

    # 2. Babaguhin ang text ng date_label gamit ang nakuhang petsa
    date_label.config(text=f"Selected Date: {selected_date}")


# Ito ang mag-aabang kung kailan magki-click ng petsa ang user
cal.bind("<<CalendarSelected>>", on_date_select)
details_label.pack(anchor="w", pady=(5, 0))
app.mainloop()