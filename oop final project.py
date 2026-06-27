import tkinter as tk
from calendar_sys import CalendarPage
from task_adder import TaskAdderPage
from tkinter import PhotoImage

root = tk.Tk()
root.title("Smart Assignment Deadline Tracker")
root.geometry("1050x650")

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




root.mainloop()