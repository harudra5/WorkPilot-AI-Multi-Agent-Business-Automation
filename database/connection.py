import sqlite3

DB_PATH = "workpilot.db"


def get_connection():
    return sqlite3.connect(DB_PATH)