# database_setup.py
import sqlite3

# Connect to the database file (it will be created if it doesn't exist)
conn = sqlite3.connect('syncguard.db')
cursor = conn.cursor()

# Create the policies table
# This table will store the time-gated access rules
cursor.execute('''
    CREATE TABLE IF NOT EXISTS policies (
        id INTEGER PRIMARY KEY,
        role TEXT NOT NULL UNIQUE,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        weekdays_only BOOLEAN NOT NULL
    )
''')

# Create the audit_log table
# This table will store a history of all important events
cursor.execute('''
    CREATE TABLE IF NOT EXISTS audit_log (
        id INTEGER PRIMARY KEY,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        event_type TEXT NOT NULL,
        details TEXT
    )
''')

# Insert a default policy for a 'junior_tech' role
# Rule: Access is only allowed from 9 AM (09:00) to 5 PM (17:00) on weekdays
try:
    cursor.execute('''
        INSERT INTO policies (role, start_time, end_time, weekdays_only)
        VALUES ('junior_tech', '09:00', '17:00',1)
    ''')
except sqlite3.IntegrityError:
    # This will prevent an error if you run the script more than once
    print("Default policy for 'junior_tech' already exists.")

# Commit the changes and close the connection
conn.commit()
conn.close()

print("Database 'syncguard.db' has been successfully created and initialized.")