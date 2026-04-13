from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .services import getCount, getCompanyList, verify, getStudentList, blacklistUser, getDrives, setApproval, getApplications
from .services import getCompanyDetailsService, getDriveDetailsService, getApplicationDetailsService

admin_bp = Blueprint('admin', __name__, url_prefix='/admin', template_folder='templates')

@admin_bp.before_request
def restrict_to_admin():
    if session.get("role") != "admin":
        return redirect(url_for('auth.login'))

@admin_bp.route('/dashboard')
def dashboard():
    companyCount, studentCount, driveCount, applicationsCount = getCount()
    stats={
        "companyCount": companyCount,
        "studentCount": studentCount,
        "driveCount": driveCount,
        "applicationsCount": applicationsCount
    }
    #Some more filtered numbers during making of charts
    return render_template('admin/Dashboard.html', stats = stats)

@admin_bp.route('/companies')
def companies():
    q = request.args.get('q', '').strip()

    notVerifiedCompanyList, verifiedCompanyList, blacklisted = getCompanyList(q)
    return render_template('admin/companies.html', 
                           notVerifiedCompanyList = notVerifiedCompanyList, 
                           verifiedCompanyList = verifiedCompanyList,
                           blacklisted = blacklisted)

@admin_bp.route('/companies/<int:companyID>')
def viewCompany(companyID):
    company, error = getCompanyDetailsService(companyID)

    if error:
        flash(error, 'error')
        return redirect(url_for('admin.dashboard'))

    return render_template('admin/company_detail.html',
                           company=company)


@admin_bp.route('/companies/<int:companyID>/verify', methods = ['POST'])
def verifyCompany(companyID):
    error = verify(companyID, 1)
    
    if error:
        flash("Something went wrong")
        return redirect(url_for('admin.companies'))
    
    flash('Company verified')
    return redirect(url_for('admin.companies'))

@admin_bp.route('/companies/<int:companyID>/reject', methods = ['POST'])
def rejectCompany(companyID):
    error = verify(companyID, -1)
    
    if error:
        flash("Something went wrong")
        return redirect(url_for('admin.companies'))
    
    flash('Company rejected')
    return redirect(url_for('admin.companies'))

@admin_bp.route('/students')
def students():
    q = request.args.get('q', '').strip()

    students = getStudentList(q)

    return render_template('admin/students.html',
                           students = students)

@admin_bp.route('/blacklist/<int:userID>', methods = ['POST'])
def blacklistRoute(userID):
    error = blacklistUser(userID)

    if error:
        flash("Something went wrong")
        return redirect(url_for('admin.dashboard'))
    
    flash('User blacklisted')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/drive')
def drives():
    pastDrives, currentDrives, cancelledDrives, pendingDrives, rejectedDrives = getDrives()

    return render_template('admin/drives.html',
                           pastDrives = pastDrives,
                           currentDrives = currentDrives,
                           cancelledDrives = cancelledDrives,
                           pendingDrives = pendingDrives,
                           rejectedDrives = rejectedDrives)

@admin_bp.route('/drive/<int:driveID>')
def viewDrive(driveID):
    drive, error = getDriveDetailsService(driveID)

    if error:
        flash(error, 'error')
        return redirect(url_for('admin.drives'))

    return render_template('admin/dirve_detail.html',
                           drive=drive)

@admin_bp.route('/drive/<int:driveID>/approve', methods = ['POST'])
def approveDrive(driveID):
    error = setApproval(driveID, 1)
    if error:
        flash("Something went wrong")
        return redirect(url_for('admin.drives'))
    flash("Drive approved")
    return redirect(url_for('admin.drives'))

@admin_bp.route('/drive/<int:driveID>/reject', methods = ['POST'])
def rejectDrive(driveID):
    error = setApproval(driveID, -1)
    if error:
        flash("Something went wrong")
        return redirect(url_for('admin.drives'))
    flash("Drive rejected")
    return redirect(url_for('admin.drives'))

@admin_bp.route('/applications')
def applications():
    applicationsList = getApplications()
    return render_template('admin/applications.html',
                           applicationsList = applicationsList)

@admin_bp.route('/application/<int:appID>')
def viewApplication(appID):
    application, error = getApplicationDetailsService(appID)

    if error:
        flash(error, 'error')
        return redirect(url_for('admin.applications'))

    return render_template('admin/application_detail.html',
                           application=application)