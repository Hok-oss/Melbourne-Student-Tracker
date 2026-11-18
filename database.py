import sqlite3
import os
# DataBase Location
DATABASE_PATH = os.path.join("database", "tracker.db")
def connect_db():
    """Connect to the SQLite database"""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
def create_tables():
    """Create all application database tables."""
    # Create a database folder if it doesn't exist
    os.makedirs("database", exist_ok = True)
    connection = connect_db
    cursor = connection.cursor()
    