import database
import tkinter as tk
from tkinter import ttk


class MainDBPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")

        # ================= HEADER =================
        header_frame = tk.Frame(self, bg="white")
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
        cards_frame = tk.Frame(self, bg="white")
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

            # Get label
            value = tk.Label(
                pad,
                text="0",
                bg="white",
                fg="black",
                font=("Times New Roman", 24, "bold")
            )
            
            value.pack(side="right")

            return value



        # Save labels
        self.pending = make_card(cards_frame, "Pending", "blue", 0)
        self.completed = make_card(cards_frame, "Completed", "green", 1)
        self.overdue = make_card(cards_frame, "Overdue", "red", 2)

        # ================= MAIN SPLIT =================
        dashboard_frame = tk.Frame(self, bg="white")
        dashboard_frame.pack(fill="both", expand=True, padx=30, pady=(20, 10))

        upcoming_frame = tk.Frame(
            dashboard_frame,
            bg="white",
            width=280,
            highlightbackground="gray",
            highlightthickness=1
        )
        upcoming_frame.pack(side="right", fill="y", padx=(15, 0))
        upcoming_frame.pack_propagate(False)

        recent_frame = tk.Frame(
            dashboard_frame,
            bg="white",
            highlightbackground="gray",
            highlightthickness=1
        )
        recent_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))

        # ================= RECENT ASSIGNMENTS =================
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

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=8
        )

        self.tree.heading("Assignment", text="Assignment")
        self.tree.heading("Subject", text="Subject")
        self.tree.heading("Due Date", text="Due Date")
        self.tree.heading("Status", text="Status")

        self.tree.column("Assignment", width=200, minwidth=150, stretch=True)
        self.tree.column("Subject", width=120, minwidth=100, stretch=True)
        self.tree.column("Due Date", width=110, minwidth=90, stretch=True)
        self.tree.column("Status", width=90, minwidth=80, stretch=True)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        # loads assignments and status
        self.load_assignments()
        self.load_status()

        # ================= BUTTONS =================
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

        # ================= UPCOMING =================
        tk.Label(
            upcoming_frame,
            text="Upcoming Deadlines",
            font=("Times New Roman", 14, "bold"),
            fg="maroon",
            bg="white"
        ).pack(anchor="w", padx=15, pady=(10, 15))

        tk.Label(
            upcoming_frame,
            text="🔴 Tomorrow",
            bg="white",
            fg="#B22222",
            font=("Times New Roman", 12, "bold")
        ).pack(anchor="w", padx=15)

        self.tomorrow_label = tk.Label(
            upcoming_frame,
            text="No upcoming deadlines",
            bg="white",
            justify="left"
        )
        self.tomorrow_label.pack(anchor="w", padx=30, pady=(0, 15))

        tk.Label(
            upcoming_frame,
            text="🟡 This Week",
            bg="white",
            fg="#DAA520",
            font=("Times New Roman", 12, "bold")
        ).pack(anchor="w", padx=15)

        self.week_label = tk.Label(
            upcoming_frame,
            text="No upcoming deadlines",
            bg="white",
            justify="left"
        )
        self.week_label.pack(anchor="w", padx=30, pady=(0, 15))

        tk.Label(
            upcoming_frame,
            text="🟢 Next Week",
            bg="white",
            fg="#2E8B57",
            font=("Times New Roman", 12, "bold")
        ).pack(anchor="w", padx=15)

        self.next_week_label = tk.Label(
            upcoming_frame,
            text="No upcoming deadlines",
            bg="white",
            justify="left"
        )
        self.next_week_label.pack(anchor="w", padx=30)
    
    def load_assignments(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = database.get_assignments()

        for row in rows:
            self.tree.insert(
                "",
                "end",
                values=(
                    row["title"],
                    row["subject"],
                    row["deadline"],
                    row["status"]
                )
            )

    def load_status(self):
        rows = database.get_assignments()

        pending = 0
        completed = 0
        overdue = 0


        for row in rows:
            status = row["status"]

            if status == "Pending":
                pending += 1
            elif status == "Completed":
                completed += 1
            elif status == "Overdue":
                overdue += 1
            
        self.pending.config(text=str(pending))
        self.completed.config(text=str(completed))
        self.overdue.config(text=str(overdue))


