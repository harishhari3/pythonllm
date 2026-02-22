"""
RoboCore AI — Flask Application Factory
"""
import os
from flask import Flask, jsonify
from flask_cors import CORS
from models import db


def create_app(test_config=None):
    app = Flask(__name__)

    # ── Configuration ──────────────────────────────────────────────────────
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path  = os.path.join(base_dir, "robocore.db")

    app.config.update(
        SECRET_KEY              = os.environ.get("SECRET_KEY", "robocore-dev-secret-2025"),
        SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", f"sqlite:///{db_path}"),
        SQLALCHEMY_TRACK_MODIFICATIONS = False,
        JSON_SORT_KEYS          = False,
    )

    if test_config:
        app.config.update(test_config)

    # ── Extensions ─────────────────────────────────────────────────────────
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # ── Blueprints ─────────────────────────────────────────────────────────
    from routes.parts      import parts_bp
    from routes.categories import categories_bp
    from routes.build      import build_bp
    from routes.ai         import ai_bp
    from routes.misc       import misc_bp

    for bp in (parts_bp, categories_bp, build_bp, ai_bp, misc_bp):
        app.register_blueprint(bp, url_prefix="/api")

    # ── Init DB ────────────────────────────────────────────────────────────
    with app.app_context():
        db.create_all()

    # ── Error handlers ─────────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"error": "Method not allowed"}), 405

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Internal server error"}), 500

    return app
