def addDrive(db, companyID, driveName, jobTitle, jobDescription, eligibility, salaryRange, jobLocation, deadline):
    db.execute('''
        insert into jobPosting (companyID, driveName, jobTitle, jobDescription, eligibility, salaryRange, jobLocation, deadline)
        values (?, ?, ?, ?, ?, ?, ?, ?)''', 
        (companyID, driveName, jobTitle, jobDescription, eligibility, salaryRange, jobLocation, deadline)
    )

def getActiveDrives(db, companyID):
    return db.execute('''
        select *
        from jobPosting
        where companyID = ?
        and isApproved = 1
        and status IS NULL
        and deadline >= DATE('now')
    ''', (companyID,)).fetchall()


def getExpiredDrives(db, companyID):
    return db.execute('''
        select *
        from jobPosting
        where companyID = ?
        and isApproved = 1
        and status IS NULL
        and deadline < DATE('now')
    ''', (companyID,)).fetchall()

def drvApplications(db, driveID):
    return db.execute('''
        select 
            a.ID,
            a.status,
            s.name,
            s.ID as studentID
        from applications a
        join students s on a.studentID = s.ID
        where a.driveID = ?
    ''', (driveID,)).fetchall()

def getDriveByID(db, driveID):
    drive = db.execute(
        'select * from jobPosting where ID = ?', (int(driveID),)
    ).fetchone()

    return drive

def getCancelledDrives(db, companyID):
    return db.execute('''
        select *
        from jobPosting
        where companyID = ?
        and status = 'cancelled'
    ''', (companyID,)).fetchall()

def cancelDrive(db, driveID, companyID):
    db.execute('''
        update jobPosting
        set status = 'cancelled'
        where ID = ?
        and companyID = ?
    ''', (int(driveID), int(companyID)))

def getPendingDrives(db, companyID):
    return db.execute('''
        select *
        from jobPosting
        where companyID = ?
        and isApproved = 0
        and deadline >= DATE('now')
    ''', (companyID,)).fetchall()

def getRejectedDrives(db, companyID):
    return db.execute('''
        select *
        from jobPosting
        where companyID = ?
        and isApproved = -1
    ''', (companyID,)).fetchall()

def updateCompanyProfile(db, companyID, name, website, description):
    db.execute('''
        update company
        set name = ?, website = ?, description = ?
        where ID = ?
    ''', (name, website, description, companyID))

def getCompanyByID(db, companyID):
    return db.execute(
        'select * from company where ID = ?', (companyID,)
    ).fetchone()

def getApplicationDetails(db, appID):
    return db.execute('''
        select a.*, 
               s.name, s.dept, s.cgpa, s.skills, s.resumePath,
               j.companyID
        from applications a
        join students s on a.studentID = s.ID
        join jobPosting j on a.driveID = j.ID
        where a.ID = ?
    ''', (int(appID),)).fetchone()

def updateApplicationStatus(db, appID, status):
    db.execute('''
        update applications
        set status = ?
        where ID = ?
    ''', (status, int(appID)))

def getShortlistedApplications(db, driveID):
    return db.execute('''
        select a.*, s.name, s.cgpa, s.resumePath
        from applications a
        join students s on a.studentID = s.ID
        where a.driveID = ?
        and a.status = 'accepted'
    ''', (int(driveID),)).fetchall()