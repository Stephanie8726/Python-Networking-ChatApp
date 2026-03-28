import sqlite3

# connect to database (or create if it doesn't exist)
conn = sqlite3.connect("data.db")
cursor = conn.cursor()

# create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS info (
    id INTEGER PRIMARY KEY,
    name TEXT,
    description TEXT
)
''')

# insert sample data
entries = [
    (1, 'Python', 'Python is a popular programming language.'),
    (2, 'TCP', 'TCP is a reliable transport protocol used in networking.'),
    (3, 'Socket', 'A socket is an endpoint for sending or receiving data across a network.'),
    (4, 'HTTP', 'HTTP is the protocol used for transferring web pages.'),
    (5, 'GUI', 'GUI stands for Graphical User Interface, allowing user interaction with visual components.')
]

# insert data if not already present
for entry in entries:
    cursor.execute("INSERT OR IGNORE INTO info (id, name, description) VALUES (?, ?, ?)", entry)

conn.commit()
conn.close()
print("Database setup complete with multiple entries.")