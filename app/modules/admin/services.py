from app.db import get_db
from .queries import getCompanyCount, getStudentCount, getDriveCount, getApplicationsCount
from .queries import getVerifiedCompanies, getNotVerifiedCompanies, verifyComp
from .queries import getStudents
from .queries import blacklist, getBlacklistedCompanies
from .queries import getActiveDrives, getExpiredDrives, getCancelledDrives, isApprovedDrive, setDriveApproval, getDriveDetails
from .queries import Applications, getCompanyDetails, getApplicationDetailsByID

def getCount():
    db = get_db()
    companyCount = getCompanyCount(db)
    studentCount = getStudentCount(db)
    driveCount = getDriveCount(db)
    applicationsCount = getApplicationsCount(db)
    return companyCount, studentCount, driveCount, applicationsCount

def getCompanyList(q):
    db = get_db()
    notVerifiedCompanyList = getNotVerifiedCompanies(db, q)
    verifiedCompanyList = getVerifiedCompanies(db, q)
    blacklisted = getBlacklistedCompanies(db)
    
    return notVerifiedCompanyList, verifiedCompanyList, blacklisted

def getCompanyDetailsService(companyID):
    db = get_db()
    company = getCompanyDetails(db, companyID)

    if not company:
        return None, "Company not found"
    
    return company, None

def getDriveDetailsService(driveID):
    db = get_db()
    drive = getDriveDetails(db, driveID)

    if not drive:
        return None, "Drive not found"
    
    return drive, None

def verify(id, isVerified):
    db = get_db()
    try:
        verifyComp(db, id, isVerified)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)
    return None

def getStudentList(q=None):
    db = get_db()
    studentList = getStudents(db, q)
    return studentList

#change all drive statuses
def blacklistUser(id):
    db = get_db()
    try:
        blacklist(db, id)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)
    return None

def getDrives():
    db = get_db()

    currentDrives = getActiveDrives(db)
    pastDrives = getExpiredDrives(db)
    cancelledDrives = getCancelledDrives(db)

    pendingDrives = isApprovedDrive(db, isApproved=0)
    rejectedDrives = isApprovedDrive(db, isApproved=-1)
    return pastDrives, currentDrives, cancelledDrives, pendingDrives, rejectedDrives

def setApproval(driveID, isApproved):
    db = get_db()

    try:
        setDriveApproval(db, driveID, isApproved)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)
    return None

def getApplications():
    db = get_db()

    applicationsList = Applications(db)
    return applicationsList

def getApplicationDetailsService(appID):
    db = get_db()

    application = getApplicationDetailsByID(db, appID)

    if not application:
        return None, "Application not found"

    return application, None