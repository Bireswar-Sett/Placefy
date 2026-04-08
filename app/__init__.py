from flask import Flask, redirect
from app.db.connection import close_connection
import click

from app.modules.auth.routes import auth_bp
from app.modules.admin.routes import admin_bp


def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'dev'

    app.teardown_appcontext(close_connection)

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    @app.cli.command('init-db')
    def init_db_command():
        from app.db.connection import get_db

        with app.app_context():
            db = get_db()

            with open("app/db/schema.sql", "r") as f:
                db.executescript(f.read())

            db.commit()
            click.echo('Database initialized.')

    @app.route("/")
    def home():
        return redirect('/login')

    return app