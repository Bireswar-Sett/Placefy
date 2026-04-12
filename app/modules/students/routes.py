from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from .services import getAvailableDrivesService, getDriveDetailsService, applyService
from .services import updateStudentProfileService, getStudentProfileService
from .services import getAppliedJobsService

student_bp = Blueprint('student', __name__, url_prefix='/student', template_folder='templates')

@student_bp.before_request
def restrict_to_student():
    if not session.get("user_id") or session.get("role") != "student":
        return redirect(url_for('auth.login'))
    
@student_bp.route('/dashboard')
def dashboard():
    q = request.args.get('q', '').strip()
    drives = getAvailableDrivesService(q)
    return render_template('student/dashboard.html', drives=drives, q=q)

@student_bp.route('/drive/<int:driveID>')
def viewDrive(driveID):
    drive = getDriveDetailsService(driveID)

    if not drive:
        flash("Drive not found", 'error')
        return redirect(url_for('student.dashboard'))

    return render_template('student/drive_detail.html',
                           drive=drive)

@student_bp.route('/apply/<int:driveID>', methods=['POST'])
def apply(driveID):
    studentID = session.get('user_id')

    error = applyService(studentID, driveID)

    if error:
        flash(error, 'error')
    else:
        flash('Applied successfully', 'success')

    return redirect(url_for('student.dashboard'))

@student_bp.route('/profile', methods=['GET', 'POST'])
def profile():
    studentID = session.get('user_id')

    if request.method == 'POST':
        name = request.form.get('name')
        dept = request.form.get('dept')
        phone = request.form.get('phone')
        skills = request.form.get('skills')
        cgpa = request.form.get('cgpa')

        file = request.files.get('resume')

        error = updateStudentProfileService(
            studentID, name, dept, phone, skills, cgpa, file
        )

        if error:
            flash(error, 'error')
        else:
            flash('Profile updated', 'success')

        return redirect(url_for('student.profile'))

    student = getStudentProfileService(studentID)

    return render_template('student/profile.html', student=student)

@student_bp.route('/applications')
def applications():
    studentID = session.get('user_id')

    apps = getAppliedJobsService(studentID)

    return render_template('student/applications.html',
                           applications=apps)