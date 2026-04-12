from datetime import date
import os
from app.db import get_db
from.queries import getAvailableDrives, getDriveDetails, applyToDrive, getDriveDeadline, getStudentByID, updateStudentProfile
from .queries import getAppliedJobs

def getAvailableDrivesService(q=None):
    db = get_db()
    drives = getAvailableDrives(db, q)
    return drives

def getDriveDetailsService(driveID):
    db = get_db()
    return getDriveDetails(db, driveID)

def applyService(studentID, driveID):
    db = get_db()

    drive = getDriveDeadline(db, driveID)

    if not drive:
        return "Drive not found"

    deadline_date = date.fromisoformat(drive['deadline'])
    if deadline_date < date.today():
        return "Drive closed"

    try:
        applyToDrive(db, studentID, driveID)
        db.commit()
    except Exception:
        db.rollback()
        return "Already applied"

    return None

def getStudentProfileService(studentID):
    db = get_db()
    return getStudentByID(db, studentID)

def updateStudentProfileService(studentID, name, dept, phone, skills, cgpa, file):
    db = get_db()

    if not name or not name.strip():
        return "Name required"

    current = getStudentByID(db, studentID)
    resumePath = current['resumePath']

    if file and file.filename:
        ext = file.filename.split('.')[-1]
        filename = f"{studentID}_resume.{ext}"

        save_path = os.path.join('static/resumes', filename)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        file.save(save_path)

        resumePath = f"resumes/{filename}"

    try:
        updateStudentProfile(db, studentID, name.strip(), dept, phone, skills, cgpa, resumePath)
        db.commit()
    except Exception as e:
        db.rollback()
        return str(e)

    return None

def getAppliedJobsService(studentID):
    db = get_db()
    return getAppliedJobs(db, studentID)