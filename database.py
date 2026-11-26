import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

def get_connection() -> sqlite3.Connection:
    """Retorna uma conexão com o banco de dados SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS execution_summaries(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                total_processed INTEGER NOT NULL,
                valid_orders INTEGER NOT NULL,
                invalid_orders INTEGER NOT NULL
            )""")

def save_record(total_processed: int, valid_orders: int, invalid_orders: int) -> None:
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO execution_summaries (total_processed, valid_orders, invalid_orders) VALUES (?, ?, ?)
        """, (total_processed, valid_orders, invalid_orders))