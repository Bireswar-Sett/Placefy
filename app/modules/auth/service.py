from app.db import get_db
from .queries import create_user, get_user_by_email

from werkzeug.security import  generate_password_hash, check_password_hash

def register_user(email, password, rank):
    db = get_db()

    existing = get_user_by_email(db, email)

    if existing:
        return None, "User already exists"
    
    hashed = generate_password_hash(password)
    try:
        create_user(db, email, hashed, rank)
        db.commit()
        return True, None

    except Exception as e:
        db.rollback()
        return None, str(e)
    
def login_user(email, password):
    db = get_db()

    user = 