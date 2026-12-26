import os
from dotenv import load_dotenv

# Loads envrionemnt variable in the .env file
load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Set secret key
    SECRET_KEY = os.environ.get('SECRET_KEY')

    # Set URL to database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI')\
        or 'sqlite:///' + os.path.join(basedir, 'app.db')

    # Set other config options
    SQLALCHEMY_TRACK_MODIFICATIONS = False