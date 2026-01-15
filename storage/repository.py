from storage.db import get_connection

def save(stock):
    conn = get_connection()
    conn.execute("INSERT INTO stocks VALUES (?,?,?,?,?,?,?)", tuple(stock.values()))
    conn.commit()
    conn.close()

def get_last():
    conn = get_connection()
    cur = conn.execute("SELECT * FROM stocks ORDER BY date DESC LIMIT 1")
    row = cur.fetchone()
    conn.close()
    return row

def get_all():
    conn = get_connection()
    cur = conn.execute("SELECT * FROM stocks")
    rows = cur.fetchall()
    conn.close()
    return rows
