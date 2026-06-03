import os

from app import create_app
from app.models import db
from app.seed import seed_data

app = create_app()

with app.app_context():
    db.create_all()
    seed_data()

if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', '1') == '1'
    use_https = os.getenv('USE_HTTPS', '0') == '1'
    ssl_context = 'adhoc' if use_https else None
    app.run(debug=debug_mode, ssl_context=ssl_context)
