from app.db import get_db
from .queries import create_user, get_user_by_email, create_company, create_student

from werkzeug.security import  generate_password_hash, check_password_hash

def register_user(db, email, password, role, isVerified):
    user = get_user_by_email(db, email)
    
    if user:
        return None, "User already exists"
    
    hashed = generate_password_hash(password)
    user_id = create_user(db, email, hashed, role, isVerified)

    return user_id, None

def register_student(email, password, name):
    db = get_db()
    
    try:
        user_id, error = register_user(db, email, password, 'student', 1)
        if error:
            raise Exception(error)
            # Make a custom exception class later only if I get time lol
        
        create_student(db, user_id, name)
        db.commit()
        user = get_user_by_email(db, email)
        return user, None
    
    except Exception as e:
        db.rollback()
        return None, str(e)
    
def register_company(email, password, name, website):
    db = get_db()

    try:
        user_id, error = register_user(db, email, password, 'company', 0)

        if error:
            raise Exception(error)
            # Make a custom exception class later only if I get time

        if not website.startswith("http"):
            website = "https://" + website

        create_company(db, user_id, name, website)
        db.commit()
        user = get_user_by_email(db, email)
        return user, None
    
    except Exception as e:
        db.rollback()
        return None, str(e)
    
def login_user(email, password):
    db = get_db()

    user = get_user_by_email(db, email)

    if not user or not check_password_hash(user['password'], password):
        return None, "Invalid Credential"
    
    if user['blacklist']:
        return None, "Account Suspended"

    if user['role'] == 'company' and user['isVerified'] != 1:
        return None, "Account not verified yet"

    return user, None    