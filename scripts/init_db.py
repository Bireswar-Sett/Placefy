from app.db.connection import get_db

def init_db():
    db = get_db()

    with open("app/db/schema.sql", "r") as f:
        db.executescript(f.read())

    db.commit()
    print("Database initialized.")


if __name__ == "__main__":
    init_db()