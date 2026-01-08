import sqlite3

def get_connection():
    """
    Returns a connection to the SQLite database.
    If the database does not exist, it will be created.
    """
    return sqlite3.connect("urls.db")
