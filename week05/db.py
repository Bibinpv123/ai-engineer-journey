# week05/db.py — SQLite: setup, prices and bookings
import sqlite3
from week05.config import DB


def setup():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS prices (city TEXT PRIMARY KEY, price INTEGER)")
    con.execute("CREATE TABLE IF NOT EXISTS bookings (id INTEGER PRIMARY KEY, name TEXT, city TEXT, date TEXT)")
    con.executemany("INSERT OR REPLACE INTO prices VALUES (?, ?)",
                    [("london", 52000), ("dubai", 18000), ("tokyo", 61000), ("singapore", 21000)])
    con.commit()


def price(city: str):
    row = sqlite3.connect(DB).execute("SELECT price FROM prices WHERE city = ?", (city.lower(),)).fetchone()
    return row[0] if row else None


def save_booking(name: str, city: str, day: str):
    con = sqlite3.connect(DB)
    con.execute("INSERT INTO bookings (name, city, date) VALUES (?, ?, ?)", (name, city, day))
    con.commit()


def bookings() -> list[tuple]:
    return sqlite3.connect(DB).execute("SELECT * FROM bookings").fetchall()


if __name__ == "__main__":
    setup(); print(price("dubai"))

# run: uv run python -m week05.db
