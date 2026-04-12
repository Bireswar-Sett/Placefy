from flask import Flask, redirect
from app.db.connection import close_connection

from app.modules.auth.routes import auth_bp
from app.modules.admin.routes import admin_bp
from app.modules.company.routes import company_bp
from app.modules.students.routes import student_bp


def create_app():
    app = Flask(__name__, static_folder='../static')

    app.config['SECRET_KEY'] = 'HGJVyukj&^&vvk75crhkm78o7bb87rk7v8cmxK776HGku6'

    app.teardown_appcontext(close_connection)

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(company_bp)
    app.register_blueprint(student_bp)


    @app.route("/")
    def home():
        return redirect('/auth/login')

    return app