def get_user_by_email(db, email):
    return db.execute(
        'select * from user where email = ?', (email,)
    ).fetchone()

def create_user(db, email, password, rank):
    db.execute(
        'insert into users (email, password) values (?, ?)', (email, password, rank)
    )