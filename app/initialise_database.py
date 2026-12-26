from flask import Flask

from config import Config
from app.extensions import db
from app.models import *

# Script to regenerate the database without entering multiple commands
def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Flask extensions here
    db.init_app(app)

    with app.app_context():
        db.create_all()
    exit()

    return app



    