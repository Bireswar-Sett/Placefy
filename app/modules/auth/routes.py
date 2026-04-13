from flask import Blueprint, request, redirect, url_for, session, render_template
from .services import login_user, register_student, register_company
from .validators import validate_login, validate_register
auth_bp = Blueprint('auth', __name__, url_prefix='/auth', template_folder='templates')

@auth_bp.route('/register/student', methods=['GET', 'POST'])
def studentRegister():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        errors = validate_register(email, password)
        if errors:
            return render_template('auth/studentRegister.html', errors=errors)

        student, error = register_student(email, password, name)

        if error:
            return render_template('auth/studentRegister.html', error = error)
        
        session['user_id'] = student['ID']
        session['role'] = student['role']

        return redirect(url_for('auth.dashboard'))

    return render_template('auth/studentRegister.html', error= None)

@auth_bp.route('/register/company', methods = ['POST', 'GET'])
def companyRegister():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        website = request.form.get('website')
        password = request.form.get('password')

        errors = validate_register(email, password)

        if errors:
            return render_template('auth/companyRegister.html', errors = errors)
        
        company, error = register_company(email, password, name, website)

        if error:
            return render_template('auth/companyRegister.html', error = error)
        
        company, error = login_user(email, password)

        if error:
            return render_template('auth/login.html', error=error)

        session['user_id'] = company['ID']
        session['role'] = company['role']

        return redirect(url_for('auth.dashboard'))
        

    return render_template('auth/companyRegister.html', error= None)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password')

        errors = validate_login(email, password)
        if errors:
            return render_template('auth/login.html', errors=errors)

        user, error = login_user(email, password)

        if error:
            return render_template('auth/login.html', error=error)

        session['user_id'] = user['ID']
        session['role'] = user['role']

        return redirect(url_for('auth.dashboard'))

    return render_template('auth/login.html', error = None)


@auth_bp.route('/dashboard')
def dashboard():
    role = session.get('role')

    if role == 'student':
        return redirect(url_for('student.dashboard'))
    elif role == 'company':
        return redirect(url_for('company.dashboard'))
    elif role == 'admin':
        return redirect(url_for('admin.dashboard'))

    return redirect(url_for('auth.login'))

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))