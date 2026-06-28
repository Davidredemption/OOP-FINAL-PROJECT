import tkinter as tk
from tkinter import ttk

# ================= MAIN WINDOW =================
app = tk.Tk()
app.title("Smart Assignment Deadline Tracker")
app.geometry("1150x700")  # Bumped slightly from 1050x650 to prevent layout squishing
app.resizable(False, False)
app.configure(bg="white")

# ================= SIDEBAR PANEL =================
sidebar = tk.Frame(app, bg="maroon", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# App Logo / Title Icon
tk.Label(sidebar, text="SMART\nASSIGNMENT\nDEADLINE\nTRACKER", bg="maroon", fg="white", font=("Times New Roman", 16, "bold"), justify="center").pack(pady=(30, 40))

# Modern Navigation Buttons Styling
def create_nav_btn(text, cmd):
    btn = tk.Button(sidebar, text=text, bg="maroon", fg="light gray", relief="flat", font=("Times New Roman", 11, "bold"), cursor="hand2", anchor="w", padx=20, pady=10, command=cmd)
    btn.pack(fill="x", padx=10, pady=2)

    # Hover Effects
    btn.bind("<Enter>", lambda e: btn.config(bg="white", fg="black"))
    btn.bind("<Leave>", lambda e: btn.config(bg="maroon", fg="light gray"))
    return btn


# ================= MAIN CONTENT WINDOW =================
content = tk.Frame(app, bg="white")
content.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# ================= PAGE 1: DASHBOARD VIEW =================
def show_dashboard():
    clear_content()

    # ================= HEADER =================
    header_frame = tk.Frame(content, bg="white")
    header_frame.pack(fill="x", padx=30, pady=(20, 10))

    tk.Label(
        header_frame,
        text="Smart Assignment Deadline Tracker",
        font=("Times New Roman", 22, "bold"),
        bg="white",
        fg="maroon"
    ).pack(anchor="w")

    tk.Label(
        header_frame,
        text="Manage your assignments efficiently.",
        font=("Arial", 11, "italic"),
        bg="white",
        fg="black"
    ).pack(anchor="w", pady=(2, 10))

    # ================= METRIC CARDS =================
    cards_frame = tk.Frame(content, bg="white")
    cards_frame.pack(fill="x", padx=30, pady=10)

    def make_card(parent, title, color, column):
        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="gray",
            highlightthickness=1
        )
        card.grid(row=0, column=column, padx=10, sticky="nsew")
        parent.grid_columnconfigure(column, weight=1)

        pad = tk.Frame(card, bg="white", padx=25, pady=20)
        pad.pack(fill="both", expand=True)

        tk.Label(
            pad,
            text=title,
            bg="white",
            fg=color,
            font=("Times New Roman", 12, "bold")
        ).pack(side="left")

        tk.Label(
            pad,
            text="0",
            bg="white",
            fg="black",
            font=("Times New Roman", 24, "bold")
        ).pack(side="right")

    make_card(cards_frame, "Pending", "blue", 0)
    make_card(cards_frame, "Completed", "green", 1)
    make_card(cards_frame, "Overdue", "red", 2)

    # ================= MAIN SPLIT CONTAINER =================
    dashboard_frame = tk.Frame(content, bg="white")
    dashboard_frame.pack(fill="both", expand=True, padx=30, pady=(20, 10))

    # Right Frame: Upcoming Deadlines Panel (Packed first to claim its space)
    upcoming_frame = tk.Frame(
        dashboard_frame,
        bg="white",
        width=280,
        highlightbackground="gray",
        highlightthickness=1
    )
    upcoming_frame.pack(
        side="right",
        fill="y",
        padx=(15, 0)
    )
    upcoming_frame.pack_propagate(False)

    # Left Frame: Recent Assignments Table + Buttons
    recent_frame = tk.Frame(
        dashboard_frame,
        bg="white",
        highlightbackground="gray",
        highlightthickness=1
    )
    recent_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(0, 15)
    )

    # ================= LEFT SIDE: RECENT ASSIGNMENTS CONTENT =================
    tk.Label(
        recent_frame,
        text="Recent Assignments",
        font=("Times New Roman", 14, "bold"),
        bg="white",
        fg="maroon"
    ).pack(anchor="w", padx=15, pady=(10, 5))

    columns = ("Assignment", "Subject", "Due Date", "Status")

    table_frame = tk.Frame(recent_frame, bg="white")
    table_frame.pack(fill="both", expand=True, padx=15, pady=(0, 10))

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=8
    )
    tree.heading("Assignment", text="Assignment")
    tree.heading("Subject", text="Subject")
    tree.heading("Due Date", text="Due Date")
    tree.heading("Status", text="Status")

    # Added stretch=True so columns adapt to layout changes fluidly
    tree.column("Assignment", width=200, minwidth=150, stretch=True, anchor="w")
    tree.column("Subject", width=120, minwidth=100, stretch=True, anchor="center")
    tree.column("Due Date", width=110, minwidth=90, stretch=True, anchor="center")
    tree.column("Status", width=90, minwidth=80, stretch=True, anchor="center")

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Action Buttons Container
    btn_frame = tk.Frame(recent_frame, bg="white")
    btn_frame.pack(fill="x", padx=15, pady=(0, 15))

    tk.Button(
        btn_frame,
        text="✔ Mark Done",
        bg="#2E8B57",
        fg="white",
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="✏ Edit",
        bg="#1E90FF",
        fg="white",
        width=10
    ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="🗑 Remove",
        bg="#B22222",
        fg="white",
        width=10
    ).pack(side="left", padx=5)

    # ================= RIGHT SIDE: UPCOMING DEADLINES CONTENT =================
    tk.Label(
        upcoming_frame,
        text="Upcoming Deadlines",
        font=("Times New Roman", 14, "bold"),
        fg="maroon",
        bg="white"
    ).pack(anchor="w", padx=15, pady=(10, 15))

    tk.Label(
        upcoming_frame,
        text="🔴  Tomorrow",
        bg="white",
        fg="#B22222",
        font=("Times New Roman", 12, "bold")
    ).pack(anchor="w", padx=15)

    tk.Label(
        upcoming_frame,
        text="No upcoming deadlines",
        bg="white",
        justify="left"
    ).pack(anchor="w", padx=30, pady=(0, 15))

    tk.Label(
        upcoming_frame,
        text="🟡  This Week",
        bg="white",
        fg="#DAA520",
        font=("Times New Roman", 12, "bold")
    ).pack(anchor="w", padx=15)

    tk.Label(
        upcoming_frame,
        text="No upcoming deadlines",
        bg="white",
        justify="left"
    ).pack(anchor="w", padx=30, pady=(0, 15))

    tk.Label(
        upcoming_frame,
        text="🟢  Next Week",
        bg="white",
        fg="#2E8B57",
        font=("Times New Roman", 12, "bold")
    ).pack(anchor="w", padx=15)

    tk.Label(
        upcoming_frame,
        text="No upcoming deadlines",
        bg="white",
        justify="left"
    ).pack(anchor="w", padx=30)


# Initialize Sidebar Buttons
create_nav_btn("Dashboard", show_dashboard)

# ================= RUN INTERFACE WINDOW =================
show_dashboard()  # Launch with Dashboard active
app.mainloop()