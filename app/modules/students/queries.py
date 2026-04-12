def getAvailableDrives(db, q=None):
    query = '''
        select j.ID, j.driveName, c.name as companyName
        from jobPosting j
        join company c on j.companyID = c.ID
        where j.isApproved = 1
        and j.status IS NULL
        and j.deadline >= DATE('now')
    '''
    params = []

    if q:
        query += '''
            and (
                c.name like ?
                or j.driveName like ?
            )
        '''
        like = f"%{q}%"
        params += [like, like]

    return db.execute(query, params).fetchall()

def getDriveDetails(db, driveID):
    return db.execute('''
        select j.*, c.name as companyName, c.website, c.description
        from jobPosting j
        join company c on j.companyID = c.ID
        where j.ID = ?
        and j.isApproved = 1
        and j.status IS NULL
    ''', (int(driveID),)).fetchone()

def applyToDrive(db, studentID, driveID):
    db.execute('''
        insert into applications (studentID, driveID)
        values (?, ?)
    ''', (int(studentID), int(driveID)))

def getDriveDeadline(db, driveID):
    return db.execute(
        'select deadline from jobPosting where ID = ?', (int(driveID),)
    ).fetchone()

def getStudentByID(db, studentID):
    return db.execute(
        'select * from students where ID = ?', (int(studentID),)
    ).fetchone()

def updateStudentProfile(db, studentID, name, dept, phone, skills, cgpa, resumePath):
    db.execute('''
        update students
        set name = ?, dept = ?, phone = ?, skills = ?, cgpa = ?, resumePath = ?
        where ID = ?
    ''', (name, dept, phone, skills, cgpa, resumePath, int(studentID)))

def getAppliedJobs(db, studentID):
    return db.execute('''
        select 
            j.driveName,
            j.jobTitle,
            c.name as companyName,
            a.status
        from applications a
        join jobPosting j on a.driveID = j.ID
        join company c on j.companyID = c.ID
        where a.studentID = ?
    ''', (int(studentID),)).fetchall()