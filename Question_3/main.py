"""
Problem 3: CSV data import to a database.
Read users (name, email) from a CSV file and insert them into a SQLite database.

Assumptions:
- users.csv has a header row with the columns "name" and "email".
- Email is the unique key and is stored in lower case; a duplicate email is skipped.
- Rows with a missing name or an invalid email are skipped with a message.
  The email check is basic (needs "@" and a dot in the domain), not full validation.
- The script is safe to run repeatedly: existing users are not inserted twice.
""" 

import csv
import sqlite3
from contextlib import closing

CSV_FILE = "users.csv"
DATABASE = "users.db"

def is_valid_email(email):

    if email.count("@") != 1:
        return False
    
    local, domain = email.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")


def create_database():

    with closing(sqlite3.connect(DATABASE)) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        connection.commit()


def read_csv():

    users = []

    try:
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not {"name", "email"}.issubset(reader.fieldnames):
                raise ValueError("CSV must contain name and email columns.")

            for line_no, row in enumerate(reader, start=2): 
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not name or not is_valid_email(email):
                    print(f"Skipping invalid record at line {line_no}: {row}")
                    continue
                users.append({"name": name, "email": email})

        print(f"Successfully read {len(users)} valid CSV records.")
    except FileNotFoundError:
        print(f"Error: CSV file '{CSV_FILE}' not found.")
    except (OSError, csv.Error, ValueError) as error:
        print("CSV Error:", error)
    return users


def insert_users(users):

    if not users:
        print("No valid records available.")
        return

    inserted = skipped = 0

    try:
        with closing(sqlite3.connect(DATABASE)) as connection:
            for user in users:
                cursor = connection.execute(
                    "INSERT INTO users (name, email) VALUES (?, ?) "
                    "ON CONFLICT(email) DO NOTHING",
                    (user["name"], user["email"]),
                )
                if cursor.rowcount == 1:
                    inserted += 1
                else:
                    skipped += 1
            connection.commit()

        print("\nDatabase insertion completed.")
        print("New records inserted:", inserted)
        print("Duplicate records skipped:", skipped)

    except sqlite3.Error as error:
        print("Database Error:", error)


def display_users():

    try:
        with closing(sqlite3.connect(DATABASE)) as connection:
            records = connection.execute(
                "SELECT id, name, email FROM users ORDER BY id"
            ).fetchall()

    except sqlite3.Error as error:
        print("Database Error:", error)
        return

    print("\n========== USER RECORDS ==========")
    if not records:
        print("No users found.")
        return
    
    for id_, name, email in records:
        print("ID:", id_)
        print("Name:", name)
        print("Email:", email)
        print("----------------------------------")


def main():
    create_database()
    users = read_csv()
    insert_users(users)
    display_users()


if __name__ == "__main__":
    main()