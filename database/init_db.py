import sqlite3

# Connect to (or create) the database
conn = sqlite3.connect("metrics.db")

# Create a cursor to execute SQL commands
cursor = conn.cursor()

# Create table to store performance metrics
cursor.execute("""
CREATE TABLE IF NOT EXISTS performance_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    endpoint TEXT,
    response_time REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# Save changes and close connection
conn.commit()
conn.close()

print("Database initialized successfully.")
