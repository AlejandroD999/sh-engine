import sqlite3

# TODO Fix import paths: possibly cretate paths.py
def connect_to_db():
    return sqlite3.connect("data/articles.db")

def table_exists(table_name):
    with connect_to_db() as conn:
        cur = conn.cursor()
        query = """
            SELECT 1
            FROM sqlite_master
            WHERE type='table'
                AND name=?
            COLLATE NOCASE
            LIMIT 1
            """
        cur.execute(query, (table_name,))
        return cur.fetchone() is not None


