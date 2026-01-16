import sqlite3

conn = sqlite3.connect('football.db')

cursor = conn.cursor()

query = """
create table if not exists football (
    id integer primary key autoincrement,
    city text,
    name text
);
"""

cursor.execute(query)
conn.commit()
conn.close()