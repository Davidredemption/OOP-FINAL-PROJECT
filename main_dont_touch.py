import tkinter as tk
from calendar_sys_fe import CalendarPage
from task_adder_fe import TaskAdderPage
from tkinter import PhotoImage
from main_db_fe import MainDBPage
from database import create_tables

create_tables()

#main window

root = tk.Tk()
root.title("Smart Assignment Deadline Tracker")
root.geometry("1366x768")

#sidebar

def show_page(page):
    page.tkraise()

sidebar = tk.Frame(root, width=220, bg="maroon")
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

#logo

logo = PhotoImage(file="puplogo.png")
logo = logo.subsample(3, 3)
logo_label = tk.Label(
    sidebar,
    image=logo,
    bg="maroon"
)
logo_label.pack(pady=(30, 10))

tk.Label(
    sidebar,
    text="Smart Assignment\nTracker",
    font=("Segoe UI", 16, "bold"),
    bg="maroon",
    fg="white"
).pack(pady=(0, 40))


#sidebar buttons


tk.Button(
    sidebar,
    text="Dashboard",
    command=lambda: show_page(dashboard),
    width=20
).pack(pady=(0,20))

tk.Button(
    sidebar,
    text="Task Adder",
    command=lambda: show_page(task_adder),
    width=20
).pack()

tk.Button(
    sidebar,
    text="Calendar",
    command=lambda: show_page(cal_page),
    width=20
).pack(pady=20)


#pages itself

content = tk.Frame(root, bg="white")
content.pack(side="right", fill="both", expand=True)

cal_page = CalendarPage(content)
cal_page.place(relwidth=1, relheight=1)

task_adder = TaskAdderPage(content)
task_adder.place(relwidth=1, relheight=1)

dashboard = MainDBPage(content)
dashboard.place(relwidth=1, relheight=1)

task_adder.dashboard = dashboard

show_page(dashboard)

def close() -> None:
    task_adder.close_connection()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", close)

root.mainloop()