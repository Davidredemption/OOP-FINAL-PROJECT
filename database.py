import mysql.connector
from datetime import date, timedelta

HOST = "localhost"
USER = "root"
PASSWORD = "root"
DATABASE = "assignment_tracker"


def create_database():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
    )

    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")

    cursor.close()
    conn.close()


def get_connection():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )


def create_tables():
    # Create the database first
    create_database()

    # Then connect to it
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            subject VARCHAR(255) NOT NULL,
            deadline DATE NOT NULL,
            reminder_type VARCHAR(50),
            status VARCHAR(20) DEFAULT 'Pending',
            notes TEXT
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

def get_assignments_by_date(selected_date):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM assignments
        WHERE deadline = %s
    """

    cursor.execute(query, (selected_date,))
    assignments = cursor.fetchall()

    cursor.close()
    conn.close()

    return assignments

def get_assignments():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    today: date = date.today()

    cursor.execute("UPDATE assignments SET status = 'Overdue' WHERE deadline < %s AND status = 'Pending'", (today,))
    cursor.execute("UPDATE assignments SET status = 'Pending' WHERE deadline >= %s AND status = 'Overdue'", (today,))
    conn.commit()

    cursor.execute("SELECT title, subject, deadline, status FROM assignments")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows

def get_upcoming_assignments(start_date, end_date):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT title, deadline
        FROM assignments
        WHERE deadline BETWEEN %s AND %s
        AND status = 'Pending'
        ORDER BY deadline
    """

    cursor.execute(query, (start_date, end_date))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows

def get_due_reminders():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    today = date.today()

    query = """
        SELECT title, deadline, reminder_type
        FROM assignments
        WHERE status = 'Pending'
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    reminders = []

    for row in rows:
        reminder = row["reminder_type"]

        if reminder == "1 Day Before":
            reminder_date = row["deadline"] - timedelta(days=1)

        elif reminder == "2 Days Before":
            reminder_date = row["deadline"] - timedelta(days=2)

        elif reminder == "1 Week Before":
            reminder_date = row["deadline"] - timedelta(days=7)

        else:
            continue

        if reminder_date == today:
            reminders.append(row)

    cursor.close()
    conn.close()

    return reminders


def mark_assignment_completed(title):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE assignments SET status = %s WHERE title = %s"
    cursor.execute(query, ("Completed", title))

    conn.commit()
    cursor.close()
    conn.close()

def remove_assignment(title):
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM assignments WHERE title = %s"
    cursor.execute(query, (title,))

    conn.commit()
    cursor.close()
    conn.close()

def edit_assignment(old_title, new_title, subject, deadline, notes, status):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE assignments SET title = %s, subject = %s, deadline = %s, notes = %s, status = %s WHERE title = %s"
    cursor.execute(query, (new_title, subject, deadline, notes, status, old_title))

    conn.commit()
    cursor.close()
    conn.close()