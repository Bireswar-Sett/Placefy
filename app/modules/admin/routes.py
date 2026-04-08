from flask import Blueprint, render_template

admin_bp = Blueprint('admin', __name__, url_prefix='/admin', template_folder='templates')

@admin_bp.route('/dashboard', mehtods=['GET', 'POST',])
def dashboard():
    return render_template('admin/Dashboard')