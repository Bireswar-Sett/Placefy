import sqlite3
import os

def init_db():
    db_path = os.path.join(os.path.dirname(__file__), '..', 'instance', 'database.db')
    schema_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'db', 'schema.sql')

    db = sqlite3.connect(db_path)
    db.execute("PRAGMA foreign_keys = ON")

    with open(schema_path, 'r') as f:
        db.executescript(f.read())

    db.commit()
    db.close()
    print("Database initialized.")

if __name__ == "__main__":
    init_db()