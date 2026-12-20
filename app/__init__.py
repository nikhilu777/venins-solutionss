from flask import Flask

from app.config import get_config
from app.extensions import csrf, db, migrate, login_manager, mail, limiter, talisman


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object(get_config(config_name))

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    mail.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)

    if app.config["TALISMAN_ENABLED"]:
        talisman.init_app(app, content_security_policy=app.config["CSP"], force_https=False)

    from app.models import User

    @login_manager.user_loader
    def load_user(user_id: str):
        return db.session.get(User, int(user_id))

    from app.blueprints.main import main_bp
    app.register_blueprint(main_bp)

    from app.blueprints.contact import contact_bp
    app.register_blueprint(contact_bp)

    from app.blueprints.careers import careers_bp
    app.register_blueprint(careers_bp)

    from app.blueprints.blog import blog_bp
    app.register_blueprint(blog_bp)

    from app.blueprints.seo import seo_bp
    app.register_blueprint(seo_bp)

    from app.blueprints.admin import admin_bp
    app.register_blueprint(admin_bp)

    from app.blueprints.ai import ai_bp
    app.register_blueprint(ai_bp)

    from flask import render_template

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(_error):
        return render_template("errors/500.html"), 500

    from app.cli import register_cli
    register_cli(app)

    return app
