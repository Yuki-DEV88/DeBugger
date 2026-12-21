import sqlite3

def get_connection():
    conn = sqlite3.connect("scans.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    return conn, cursor

def init_db():
    conn, cursor = get_connection()         
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT,
            explanation TEXT,
            fixed_code TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_scan(code, explanation, fixed_code,):
    conn, cursor = get_connection()
    cursor.execute(
        "INSERT into scans (code, explanation, fixed_code) VALUES (?, ?, ?)",
        (code, explanation, fixed_code)
    )
    conn.commit()
    conn.close()


def get_scans():
    conn, cursor = get_connection()
    rows = cursor.execute("SELECT * FROM scans ORDER BY id DESC").fetchall()
    result = [dict(row) for row in rows] 
    conn.close()
    return result

if __name__ == "__main__":
    init_db()
    save_scan("print('Hello'", "Missing closing parenthesis", "print('Hello')")
    print(get_scans())