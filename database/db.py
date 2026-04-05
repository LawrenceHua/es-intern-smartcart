"""
SQLite Database Setup

TODO: Set up SQLite database for shopping lists and items.
"""

import sqlite3
import os

DB_PATH = "data/smartcart.db"


def get_db():
    """Get database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    TODO: Create the database tables.

    Tables needed:
    - shopping_lists (id, name, created_at)
    - list_items (id, list_id, name, quantity, aisle, checked, added_at)
    - price_history (id, item_name, price, store, recorded_at)
    """
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS shopping_lists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # TODO: Create more tables
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized!")
