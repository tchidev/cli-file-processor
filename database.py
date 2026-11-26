import os
import sqlite3

# guarda o nome/caminho que o arquivo fisico onde o banco de dados será armazenado, no caso o database.db, que será criado na mesma pasta do arquivo database.py
DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

# aqui cria a conexão com o banco de dados SQLite e retorna a conexão?
# abre um canal de conexão com o banco de dados SQLite e devolve a conexão para que outras funçõe spossam interagir com o banco de dados.
def get_connection() -> sqlite3.Connection:
    """Retorna uma conexão com o banco de dados SQLite."""
    # Abre o arquivo .db (ou cria se não existir) e retorna a conexão.
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# o q é o init_db() ->serve para preparar o banco (criar as tabelas caso o arquivo .db ainda esteja vazio)
def init_db() -> None:
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS execution_summaries(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                total_processed INTEGER NOT NULL,
                valid_orders INTEGER NOT NULL,
                invalid_orders INTEGER NOT NULL
            )""")


# pra que serve o def save_record(valor_1: str, valor: float) -> None:?
# imagino q para persistir os dados no banco de dados
def save_record(total_processed: int, valid_orders: int, invalid_orders: int) -> None:
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO execution_summaries (total_processed, valid_orders, invalid_orders) VALUES (?, ?, ?)
        """, (total_processed, valid_orders, invalid_orders))