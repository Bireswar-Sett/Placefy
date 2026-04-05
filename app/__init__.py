from flask import Flask, redirect
from app.db.connection import close_connection
from app.modules.auth.routes import auth_bp

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'dev'

    app.teardown_appcontext(close_connection)

    app.register_blueprint(auth_bp)

    @app.route("/")
    def home():
        return redirect('/login')

    return app