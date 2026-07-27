from flask import Flask, render_template, Blueprint
from flask_login import LoginManager
from config import Config
from database.collections import users_col
from database.seed import seed_data
from database.mongo import USING_MEMORY_DB
from models.user import User

from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.disaster import disaster_bp
from routes.weather import weather_bp
from routes.map import map_bp
from routes.chatbot import chatbot_bp
from routes.shelter import shelter_bp
from routes.analytics import analytics_bp
from routes.profile import profile_bp
from routes.admin import admin_bp

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html")


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        try:
            if USING_MEMORY_DB:
                doc = users_col.find_one({"_id": int(user_id)})
            else:
                from bson.objectid import ObjectId
                doc = users_col.find_one({"_id": ObjectId(user_id)})

            if doc:
                return User(doc)

        except Exception as e:
            print("load_user() error:", e)

        return None

    # Register Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(disaster_bp)
    app.register_blueprint(weather_bp)
    app.register_blueprint(map_bp)
    app.register_blueprint(chatbot_bp)
    app.register_blueprint(shelter_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(admin_bp)

    # Error Pages
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    # Seed Database
    with app.app_context():
        print("=" * 50)
        print("Starting ResQAI...")
        print(f"Using Memory DB : {USING_MEMORY_DB}")
        seed_data()
        print("Database seeded successfully.")
        print("=" * 50)

    return app


app = create_app()

if __name__ == "__main__":
    print("ResQAI Server Starting...")
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)