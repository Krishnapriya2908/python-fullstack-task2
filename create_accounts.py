import sqlite3
conn=sqlite3.connect("Database.db")
conn.execute("CREATE TABLE IF NOT EXISTS accounts (id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXTNOT NULL)")
conn.commit()
conn.close()