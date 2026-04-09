from flask import Blueprint, render_template

student_bp = Blueprint('student', __name__, url_prefix='/student', template_folder='templates')

@student_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    return render_template('student/Dashboard.html')