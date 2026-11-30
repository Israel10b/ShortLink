
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("shortlink.db")


def initialize_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS links (
            code TEXT PRIMARY KEY,
            url TEXT NOT NULL
        )
    """)

    # Complete the missing steps here
    #
    connection.commit()
    connection.close()



def save_link(code, url):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO links (code, url) VALUES (?, ?)",
        (code, url)
    )

    connection.commit()
    connection.close()


def get_link(code):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT url FROM links WHERE code = ?",
        (code,)
    )

    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None
    else:
        return result[0]


initialize_database()
