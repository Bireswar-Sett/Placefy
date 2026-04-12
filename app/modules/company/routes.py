from flask import Blueprint, render_template, session, redirect, request, url_for, flash
from .services import postDrive, getDrives, cancelDriveService, getTentativeDrives
from .services import updateProfile, getCompanyProfile, getShortlistedApplicationsService
from .services import getApplicationDetailsService, updateApplicationStatusService, driveApplicationsService

company_bp = Blueprint('company', __name__, url_prefix='/company', template_folder='templates')

@company_bp.before_request
def restrict_to_company():
    if not session.get("user_id") or session.get("role") != "company":
        return redirect(url_for('auth.login'))

@company_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    companyID = session.get('user_id')
    activeDrives, pastDrives = getDrives(companyID)
    return render_template('company/Dashboard.html',
                           activeDrives = activeDrives,
                           pastDrives = pastDrives)

@company_bp.route('/company/applications/<int:driveID>')
def getDriveApplications(driveID):
    companyID = session.get('user_id')

    applications, drive, error = driveApplicationsService(driveID, companyID)

    if error:
        flash(error, 'error')
        return redirect(url_for('company.dashboard'))

    return render_template('company/applications.html',
                           applications=applications,
                           drive=drive)

@company_bp.route('/createDrive', methods=['GET', 'POST'])
def createDrive():
    companyID = session.get('user_id')

    if request.method == 'POST':
        driveName = request.form.get('driveName')
        jobTitle = request.form.get('jobTitle')
        jobDescription = request.form.get('jobDescription')
        eligibility = request.form.get('eligibility')
        salaryRange = request.form.get('salaryRange')
        jobLocation = request.form.get('jobLocation')
        deadline = request.form.get('deadline')

        error = postDrive(
            companyID,
            driveName,
            jobTitle,
            jobDescription,
            eligibility,
            salaryRange,
            jobLocation,
            deadline
        )

        if error:
            flash(error, 'error')
        else:
            flash('Drive created successfully', 'success')
            return redirect(url_for('company.dashboard'))

    return render_template('company/create_drive.html')

@company_bp.route('/drive/<int:driveID>/cancel', methods=['POST'])
def cancel(driveID):
    companyID = session.get('user_id')

    error = cancelDriveService(driveID, companyID)

    if error:
        flash(error, 'error')
    else:
        flash('Drive cancelled', 'success')

    return redirect(url_for('company.dashboard'))

@company_bp.route('/tentative')
def tentativeDrives():
    companyID = session.get('user_id')

    cancelled, pending, rejected = getTentativeDrives(companyID)

    return render_template('company/manage.html',
                           cancelledDrives=cancelled,
                           pendingDrives=pending,
                           rejectedDrives=rejected)

@company_bp.route('/profile', methods=['GET', 'POST'])
def profile():
    companyID = session.get('user_id')

    if request.method == 'POST':
        name = request.form.get('name')
        website = request.form.get('website')
        description = request.form.get('description')

        error = updateProfile(companyID, name, website, description)

        if error:
            flash(error, 'error')
        else:
            flash('Profile updated', 'success')

        return redirect(url_for('company.profile'))

    company = getCompanyProfile(companyID)

    return render_template('company/profile.html', company=company)

@company_bp.route('/application/<int:appID>')
def viewApplication(appID):
    companyID = session.get('user_id')

    application, error = getApplicationDetailsService(appID, companyID)

    if error:
        flash(error, 'error')
        return redirect(url_for('company.dashboard'))

    return render_template('company/application_detail.html',
                           application=application)

@company_bp.route('/application/<int:appID>/update', methods=['POST'])
def updateApplication(appID):
    companyID = session.get('user_id')
    status = request.form.get('status')

    error = updateApplicationStatusService(appID, status, companyID)

    if error:
        flash(error, 'error')
    else:
        flash('Status updated', 'success')

    return redirect(request.referrer)

@company_bp.route('/drive/<int:driveID>/shortlisted')
def shortlisted(driveID):
    companyID = session.get('user_id')

    shortlisted, error = getShortlistedApplicationsService(driveID, companyID)

    if error:
        flash(error, 'error')
        return redirect(url_for('company.dashboard'))

    return render_template('company/shortlisted.html',
                           applications=shortlisted)