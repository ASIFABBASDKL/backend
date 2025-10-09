from backend.app_factory import create_app
from backend.extensions import db
from flask_migrate import Migrate

app = create_app()
migrate = Migrate(app, db)
