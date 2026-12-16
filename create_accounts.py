import sqlite3
conn = sqlite3.connect("database.db")
for row in conn.execute("SELECT * FROM accounts").fetchall():
    print(row)
conn.close()