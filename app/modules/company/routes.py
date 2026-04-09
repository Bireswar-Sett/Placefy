from flask import Blueprint, render_template

company_bp = Blueprint('company', __name__, url_prefix='/company', template_folder='templates')

@company_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    return render_template('company/Dashboard.html')