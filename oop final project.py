import tkinter as tk
from calendar_sys import CalendarPage

root = tk.Tk()
root.title("Smart Assignment Deadline Tracker")
root.geometry("1050x650")

page = CalendarPage(root)
page.pack(fill="both", expand=True)

root.mainloop()