import sqlite3
import os
from werkzeug.security import generate_password_hash

def seed_db():
    db_path = os.path.join(os.path.dirname(__file__), '..', 'instance', 'database.db')
    
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA foreign_keys = ON")

    admins = [
        ('admin@placefy.com', generate_password_hash('admin123'), 'admin', 0, 1),
    ]

    for email, password, role, blacklist, isVerified in admins:
        db.execute(
            'insert or ignore into users (email, password, role, blacklist, isVerified) values (?, ?, ?, ?, ?)',
            (email, password, role, blacklist, isVerified)
        )

    db.commit()
    db.close()
    print("Database seeded.")

if __name__ == "__main__":
    seed_db()