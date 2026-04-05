from flask import Blueprint, request
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    mail = request.form['email']

    return f'hello {mail}', mail