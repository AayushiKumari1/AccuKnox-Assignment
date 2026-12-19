"""
Problem 1: API data retrieval and storage.
Fetch books from a REST API, store them in a local SQLite database, display them.

Assumptions:

- The Open Library API is used to fetch book details. No API key is required.
- The search keyword is "Python", and the first 10 results are selected.
- The book title, author name, and publication year are collected.
- Missing author names are stored as "Unknown".
- Missing publication years are stored as NULL.
- Duplicate records with the same title, author, and publication year are skipped.

"""

import sqlite3

import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = "books.db"

def fetch_books(query="python", limit=10):

    try:
        response = requests.get(API_URL, params={"q": query, "limit": limit}, timeout=15)
        response.raise_for_status()
        return response.json().get("docs", [])
    
    except (requests.RequestException, ValueError) as error:
        print("API Error:", error)
        return []

def create_database(conn):

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)
    
    conn.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_books_unique
        ON books (title, author, IFNULL(publication_year, 0))
    """)

def insert_books(conn, books):

    rows = []

    for book in books:

        title = book.get("title")

        if not title:
            continue

        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"
        rows.append((title, author, book.get("first_publish_year")))

    before = conn.total_changes

    conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        rows,
    )
    conn.commit()

    print(f"{conn.total_changes - before} new books inserted ({len(rows)} fetched).")


def display_books(conn):

    records = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id"
    ).fetchall()

    print("\n========== BOOK RECORDS ==========")
    for id_, title, author, year in records:
        print("ID:", id_)
        print("Title:", title)
        print("Author:", author)
        print("Publication Year:", year if year else "Unknown")
        print("----------------------------------")
    print(f"Total books in database: {len(records)}")


def main():

    books = fetch_books()

    if not books:
        print("No books fetched. Check your internet connection or the API URL.")
        return

    conn = sqlite3.connect(DB_PATH)

    try:
        create_database(conn)
        insert_books(conn, books)
        display_books(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()