def get_user_by_email(db, email):
    return db.execute(
        'select * from users where email = ?', (email,)
    ).fetchone()

def create_user(db, email, password, role, isVerified):
    cursor = db.execute(
        'insert into users (email, password, role, isVerified) values (?, ?, ?, ?)', (email, password, role, isVerified)
    )
    return cursor.lastrowid

def create_student(db, ID, name):
    db.execute(
        'insert into students (ID, name) values (?, ?)', (int(ID), name)
    )

def create_company(db, ID, name, website):
    db.execute(
        'insert into company (ID, name, website) values (?, ?, ?)', (int(ID), name, website)
    )