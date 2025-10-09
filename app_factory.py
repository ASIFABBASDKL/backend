from flask import Flask, jsonify, render_template
from flask_cors import CORS

from backend.config import Config
from backend.extensions import db, migrate, jwt, mail
from backend.routes import init_routes
from backend.socket_io_instance import init_socket_io
from backend.models import User
from werkzeug.security import generate_password_hash
import os


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    # 🔹 Extensions init
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    mail.init_app(app)

    # 🔹 Register blueprints
    init_routes(app)
    init_socket_io(app)

    # 🔹 JWT error handlers
    @jwt.invalid_token_loader
    def invalid_token_response(reason):
        return jsonify({'success': False, 'message': 'Invalid token'}), 422

    @jwt.unauthorized_loader
    def unauthorized_response(reason):
        return jsonify({'success': False, 'message': 'Missing or invalid token'}), 401

    # 🔹 Home route → login.html
    @app.route('/')
    def home():
        return render_template('auth/login.html')

    # 🔹 Auto-create default admin user
    with app.app_context():
        try:
            if not User.query.filter_by(email="admin@example.com").first():
                admin_password = os.getenv("ADMIN_PASSWORD", "password")  # env var ya default password
                admin_user = User(
                    name="Admin User",
                    email="admin@example.com",
                    phone_number=None,
                    role="ADMIN",  # ✅ consistent uppercase
                    email_confirmed=True,
                    password=generate_password_hash(admin_password)
                )
                db.session.add(admin_user)
                db.session.commit()
                print("✅ Default admin user created: admin@example.com /", admin_password)
            else:
                print("ℹ️ Admin user already exists")
        except Exception as e:
            print(f"❌ Failed to create default admin: {e}")

    return app
