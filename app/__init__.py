
import os
import secrets
from pathlib import Path
from datetime import timedelta
from flask import Flask
from flask_login import LoginManager
from .models import db, User
from .constants import CATEGORY_LABELS
from .services.utils import category_label


def _load_dotenv():
    root = Path(__file__).resolve().parent.parent
    env_file = root / '.env'
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, value = line.split('=', 1)
        os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Для доступа к странице выполните вход.'


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY') or secrets.token_hex(32)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///pc_picker.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['REMEMBER_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=1)

    use_https = os.getenv('USE_HTTPS', '0') == '1'
    app.config['PREFERRED_URL_SCHEME'] = 'https' if use_https else 'http'
    app.config['SESSION_COOKIE_SECURE'] = use_https
    app.config['REMEMBER_COOKIE_SECURE'] = use_https

    db.init_app(app)
    login_manager.init_app(app)

    app.jinja_env.globals['CATEGORY_LABELS'] = CATEGORY_LABELS
    app.jinja_env.filters['category_label'] = category_label

    from .blueprints.main import main_bp
    from .blueprints.auth import auth_bp
    from .blueprints.catalog import catalog_bp
    from .blueprints.builder import builder_bp
    from .blueprints.account import account_bp
    from .blueprints.admin import admin_bp
    from .blueprints.shop import shop_bp
    from .blueprints.autopick import autopick_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(catalog_bp)
    app.register_blueprint(builder_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(shop_bp)
    app.register_blueprint(autopick_bp)

    from .services.cart_service import cart_count

    @app.context_processor
    def inject_cart_meta():
        return {'cart_count': cart_count()}

    @app.after_request
    def apply_security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response.headers['Cache-Control'] = 'no-store'
        csp = "default-src 'self' https://cdn.jsdelivr.net; img-src 'self' data:; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net"
        response.headers['Content-Security-Policy'] = csp
        if app.config.get('SESSION_COOKIE_SECURE'):
            response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        return response

    return app
