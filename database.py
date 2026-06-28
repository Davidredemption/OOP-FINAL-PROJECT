import mysql.connector

HOST = "localhost"
USER = "root"
PASSWORD = "insert_password"
DATABASE = "assignment_tracker"


def create_database():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password="insert_password"
    )

    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")

    cursor.close()
    conn.close()


def get_connection():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password="insert_password",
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

    cursor.execute("SELECT title, subject, deadline, status FROM assignments")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows