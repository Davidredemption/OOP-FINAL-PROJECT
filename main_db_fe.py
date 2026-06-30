import database
import tkinter as tk
from datetime import date, timedelta
from tkinter import ttk
from tkinter import messagebox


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
            width=12,
            command=self.mark_as_done
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="✏ Edit",
            bg="#1E90FF",
            fg="white",
            width=10,
            command=self.edit
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="🗑 Remove",
            bg="#B22222",
            fg="white",
            width=10,
            command=self.remove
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

        self.load_upcoming_deadlines()
        self.after(500, self.check_reminders)

    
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

    def mark_as_done(self):
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select an assignment from the list first!")
            return

        item_values = self.tree.item(selected_item, "values")
        assignment_title = item_values[0]

        try:
            database.mark_assignment_completed(assignment_title)

            item_values = self.tree.item(selected_item, "values")
            assignment_title = item_values[0]
            status = item_values[3]

            if status == "Completed":
                messagebox.showinfo("Error", "Already Marked as Done.")
            else:
                messagebox.showinfo("Success", f"'{assignment_title}' marked as completed.")
                self.refresh_dashboard()

        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to update task: {e}")

    def remove(self):
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select an assignment from the list first.")
            return

        item_values = self.tree.item(selected_item, "values")
        assignment_title = item_values[0]

        confirmation = messagebox.askyesno("DELETING DATA", "Are you sure you want to delete this assignment?")

        if confirmation:
            try:
                database.remove_assignment(assignment_title)
                messagebox.showinfo("Success", f"'{assignment_title}' has been deleted.")
                self.refresh_dashboard()

            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to update task: {e}")

        else:
            pass

    def edit(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select an assignment from the list first.")
            return

        item_values = self.tree.item(selected_item, "values")
        assignment_title = item_values[0]
        assignment_subject = item_values[1]
        assignment_deadline = item_values[2]

        assignment_notes = ""

        try:
            conn = database.get_connection()
            cursor = conn.cursor()

            query = "SELECT notes FROM assignments WHERE title = %s"
            cursor.execute(query, (assignment_title,))
            result = cursor.fetchone()

            if result and result[0] is not None:
                assignment_notes = result[0]

            cursor.close()
            conn.close()

        except Exception as e:
            print(f"Error fetching notes: {e}")

        COLOR_PRIMARY = "#8A1C14"
        COLOR_BG = "#F4F4F4"
        COLOR_TEXT = "#333333"
        COLOR_WHITE = "#FFFFFF"

        popup = tk.Toplevel(self)
        popup.title("Edit Assignment")
        popup.geometry("420x380")
        popup.configure(bg=COLOR_BG)

        popup.grab_set()
        popup.resizable(False, False)

        header_frame = tk.Frame(popup, bg=COLOR_PRIMARY, height=50)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        header_label = tk.Label(
            header_frame,
            text="Modify Assignment Details",
            fg=COLOR_WHITE,
            bg=COLOR_PRIMARY,
            font=("Helvetica", 11, "bold")
        )
        header_label.pack(pady=12)

        form_frame = tk.Frame(popup, bg=COLOR_BG, padx=25, pady=20)
        form_frame.pack(fill="both", expand=True)

        label_font = ("Helvetica", 10, "bold")
        entry_font = ("Helvetica", 10)

        # Row 0: Assignment Name
        tk.Label(form_frame, text="Assignment Name:", bg=COLOR_BG, fg=COLOR_TEXT, font=label_font).grid(row=0, column=0,
                                                                                                        sticky="w",
                                                                                                        pady=8)
        entry_name = tk.Entry(form_frame, font=entry_font, width=28)
        entry_name.insert(0, assignment_title)
        entry_name.grid(row=0, column=1, pady=8, padx=5, sticky="w")

        # Row 1: Subject
        tk.Label(form_frame, text="Subject / Course:", bg=COLOR_BG, fg=COLOR_TEXT, font=label_font).grid(row=1,
                                                                                                         column=0,
                                                                                                         sticky="w",
                                                                                                         pady=8)
        entry_subject = tk.Entry(form_frame, font=entry_font, width=28)
        entry_subject.insert(0, assignment_subject)
        entry_subject.grid(row=1, column=1, pady=8, padx=5, sticky="w")

        # Row 2: Due Date
        tk.Label(form_frame, text="Due Date (YYYY-MM-DD):", bg=COLOR_BG, fg=COLOR_TEXT, font=label_font).grid(row=2,
                                                                                                              column=0,
                                                                                                              sticky="w",
                                                                                                              pady=8)
        entry_date = tk.Entry(form_frame, font=entry_font, width=28)
        entry_date.insert(0, assignment_deadline)
        entry_date.grid(row=2, column=1, pady=8, padx=5, sticky="w")

        # Row 3: Notes
        tk.Label(form_frame, text="Notes:", bg=COLOR_BG, fg=COLOR_TEXT, font=label_font).grid(row=3, column=0,
                                                                                              sticky="w", pady=8)
        entry_notes = tk.Entry(form_frame, font=entry_font, width=28)
        entry_notes.insert(0, assignment_notes)
        entry_notes.grid(row=3, column=1, pady=8, padx=5, sticky="w")

        # Row 4: Status
        tk.Label(form_frame, text="Status:", bg=COLOR_BG, fg=COLOR_TEXT, font=label_font).grid(row=4, column=0,
                                                                                               sticky="w", pady=8)

        # Create the dropdown menu
        combo_status = ttk.Combobox(form_frame, font=entry_font, width=26, state="readonly")
        combo_status['values'] = ("Pending", "Completed")

        current_status = item_values[3] if len(item_values) > 3 else "Pending"
        combo_status.set(current_status)

        combo_status.grid(row=4, column=1, pady=8, padx=5, sticky="w")

        def save_changes():
            updated_name = entry_name.get().strip()
            updated_subject = entry_subject.get().strip()
            updated_date = entry_date.get().strip()
            updated_notes = entry_notes.get().strip()
            updated_status = combo_status.get().strip()

            if not updated_name or not updated_subject or not updated_date:
                messagebox.showwarning("Validation Error", "All fields must be filled out.", parent=popup)
                return

            try:
                database.edit_assignment(assignment_title, updated_name, updated_subject, updated_date, updated_notes, updated_status)
                self.refresh_dashboard()

            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to update task: {e}")

            messagebox.showinfo("Success", "Assignment details updated successfully!", parent=popup)
            popup.destroy()

        btn_frame = tk.Frame(form_frame, bg=COLOR_BG)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=25, sticky="ew")

        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)

        btn_cancel = tk.Button(
            btn_frame,
            text="Cancel",
            command=popup.destroy,
            bg="#D1D1D1",
            fg=COLOR_TEXT,
            font=("Helvetica", 9, "bold"),
            padx=15,
            pady=6,
            bd=0,
            cursor="hand2"
        )
        btn_cancel.grid(row=0, column=0, padx=10, sticky="e")

        btn_save = tk.Button(
            btn_frame,
            text="Save Changes",
            command=save_changes,
            bg=COLOR_PRIMARY,
            fg=COLOR_WHITE,
            font=("Helvetica", 9, "bold"),
            padx=15,
            pady=6,
            bd=0,
            cursor="hand2"
        )
        btn_save.grid(row=0, column=1, padx=10, sticky="w")

    def load_upcoming_deadlines(self):
        today = date.today()

        rows = database.get_upcoming_assignments(
            today + timedelta(days=1),
            today + timedelta(days=14)
        )

        tomorrow_tasks = []
        week_tasks = []
        next_week_tasks = []

        for row in rows:
            days = (row["deadline"] - today).days
            text = f"• {row['title']} ({row['deadline']})"

            if days == 1:
                tomorrow_tasks.append(text)
            elif 2 <= days <= 7:
                week_tasks.append(text)
            elif 8 <= days <= 14:
                next_week_tasks.append(text)

        self.tomorrow_label.config(
            text="\n".join(tomorrow_tasks) if tomorrow_tasks else "No upcoming deadlines"
        )

        self.week_label.config(
            text="\n".join(week_tasks) if week_tasks else "No upcoming deadlines"
        )

        self.next_week_label.config(
            text="\n".join(next_week_tasks) if next_week_tasks else "No upcoming deadlines"
        )

    def check_reminders(self):
        reminders = database.get_due_reminders()

        if not reminders:
            return

        message = ""

        for task in reminders:
            message += (
                f"• {task['title']}\n"
                f"Deadline: {task['deadline']}\n\n"
            )

        messagebox.showinfo(
            "Assignment Reminder",
            f"The following assignments are approaching their deadlines:\n\n{message}"
        )


    def refresh_dashboard(self):
        self.load_assignments()
        self.load_status()
        self.load_upcoming_deadlines()

