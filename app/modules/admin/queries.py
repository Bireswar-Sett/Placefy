def getCompanyCount(db):
    count = db.execute(
        'select count(*) as companyCount from company'
    ).fetchone()
    return count['companyCount']

def getStudentCount(db):
    count = db.execute(
        'select count(*) as studentCount from students'
    ).fetchone()
    return count['studentCount']

def getDriveCount(db):
    count = db.execute(
        'select count(*) as driveCount from jobPosting'
    ).fetchone()
    return count['driveCount']    

def getApplicationsCount(db):
    count = db.execute(
        'select count(*) as applicationsCount from applications'
    ).fetchone()
    return count['applicationsCount']

def getVerifiedCompanies(db, q=None):
    query = '''
        select c.*
        from company c
        join users u on c.ID = u.ID
        where u.role = 'company'
        and isVerified = 1
        and blacklist = 0
    '''
    params = []
    #For more filters later on if time permits
    if q:
        query += ' and c.name like ?'
        params.append(f"%{q}%")
    companies = db.execute(query, params).fetchall()
    return companies

def getNotVerifiedCompanies(db, q=None):
    query = '''
        select c.*
        from company c
        join users u on c.ID = u.ID
        where u.role = 'company'
        and u.isVerified in (0, -1)
    '''
    params = []

    if q:
        query += ' and c.name like ?'
        params.append(f"%{q}%")
    companies = db.execute(query, params).fetchall()
    return companies

def verifyComp(db, id, isVerified):
    db.execute(
        'update users set isVerified = ? where ID = ?', (isVerified, int(id))
        )
    
def getStudents(db, q = None):
    query = '''
        select *
        from students s
        join users u on s.ID = u.ID
        '''
    
    params = []

    if q:
        query += ' where s.name like ?'
        params.append(f"%{q}%")

    students = db.execute(query, params).fetchall()
    return students

def blacklist(db, id):
    db.execute(
        'update users set blacklist = 1 where ID = ?', (int(id),)
    )

def getActiveDrives(db):
    return db.execute('''
        select *
        from jobPosting
        where isApproved = 1
        and deadline >= DATE('now') and status is NULL
    ''').fetchall()


def getExpiredDrives(db):
    return db.execute('''
        select *
        from jobPosting
        where isApproved = 1
        and deadline < DATE('now') and status is NULL
    ''').fetchall()

def getCancelledDrives(db):
    return db.execute(
        "select * from jobPosting where status = 'cancelled'"
    ).fetchall()

def isApprovedDrive(db, isApproved = 0):
    isApprovedDriveList = db.execute(
        'select * from jobPosting where isApproved = ?', (isApproved,)
    ).fetchall()
    return isApprovedDriveList

def setDriveApproval(db, driveID, isApproved):
    db.execute(
        'update jobPosting set isApproved = ? where ID = ?', (isApproved, int(driveID))
    )

def Applications(db):
    return db.execute(
        'select * from applications'
    ).fetchall()

def getBlacklistedCompanies(db):
    return db.execute(
        '''
        select c.*
        from company c
        join users u on c.ID = u.ID
        where u.blacklist = 1
        '''
    ).fetchall()