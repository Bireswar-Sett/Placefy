from app.db import get_db
from .queries import addDrive, drvApplications, getDriveByID, getActiveDrives, getExpiredDrives, cancelDrive, getCancelledDrives
from .queries import getPendingDrives, getRejectedDrives
from.queries import updateCompanyProfile, getCompanyByID
from .queries import getApplicationDetails, updateApplicationStatus, getShortlistedApplications

def postDrive(companyID, driveName, jobTitle, jobDescription, eligibility, salaryRange, jobLocation, deadline):
    db = get_db()

    try:
        addDrive(db, companyID, driveName, jobTitle, jobDescription, eligibility, salaryRange, jobLocation, deadline)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)
    return None

def getDrives(companyID):
    db = get_db()

    active = getActiveDrives(db, companyID)
    expired = getExpiredDrives(db, companyID)

    return active, expired

def driveApplicationsService(driveID, companyID):
    db = get_db()

    drive = getDriveByID(db, driveID)

    if not drive:
        return None, None, "Drive not found"

    if drive['companyID'] != companyID:
        return None, None, "Unauthorized"

    applications = drvApplications(db, driveID)

    return applications, drive, None

def getDrive(driveID):
    db = get_db()
    drive = getDriveByID(db, driveID)
    return drive

def cancelDriveService(driveID, companyID):
    db = get_db()

    try:
        cancelDrive(db, driveID, companyID)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)
    
    return None

def getTentativeDrives(companyID):
    db = get_db()

    cancelled = getCancelledDrives(db, companyID)
    pending = getPendingDrives(db, companyID)
    rejected = getRejectedDrives(db, companyID)

    return cancelled, pending, rejected

def getCompanyProfile(companyID):
    db = get_db()
    return getCompanyByID(db, companyID)


def updateProfile(companyID, name, website, description):
    db = get_db()

    if not name or not name.strip():
        return "Company name required"

    try:
        updateCompanyProfile(db, companyID, name.strip(), website, description)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)

    return None

def getApplicationDetailsService(appID, companyID):
    db = get_db()

    application = getApplicationDetails(db, appID)

    if not application:
        return None, "Application not found"

    if application['companyID'] != companyID:
        return None, "Unauthorized access"

    return application, None

def updateApplicationStatusService(appID, status, companyID):
    db = get_db()

    application = getApplicationDetails(db, appID)

    if not application:
        return "Application not found"

    if application['companyID'] != companyID:
        return "Unauthorized"

    if status not in ['accepted', 'rejected']:
        return "Invalid status"

    try:
        updateApplicationStatus(db, appID, status)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)

    return None

def getShortlistedApplicationsService(driveID, companyID):
    db = get_db()

    drive = getDriveByID(db, driveID)

    if not drive:
        return None, "Drive not found"

    if drive['companyID'] != companyID:
        return None, "Unauthorized"

    shortlisted = getShortlistedApplications(db, driveID)
    return shortlisted, None