import sqlite3

def init_db():
    conn = sqlite3.connect('court.db')
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS queries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    case_type TEXT, case_no TEXT, year TEXT,
                    raw_response TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                 )""")
    conn.commit()
    conn.close()

def log_query(case_type, case_no, year, raw_response):
    conn = sqlite3.connect('court.db')
    c = conn.cursor()
    c.execute('INSERT INTO queries (case_type, case_no, year, raw_response) VALUES (?, ?, ?, ?)',
              (case_type, case_no, year, raw_response))
    conn.commit()
    conn.close()