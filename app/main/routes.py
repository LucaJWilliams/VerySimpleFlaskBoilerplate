# Import the main blueprint for routing
from app.main import bp

# Import all required functions from the flask library
from flask import render_template, session

# Import custom database functions
from app.app import addToDB, removeFromDB

# Import database
from app.extensions import db

# Import all required models from the models file
from app.models import *

# Route for the home page of the website
@bp.route('/')
def home():
    # Send the home page to the browser for rendering
    return render_template('index.html')
