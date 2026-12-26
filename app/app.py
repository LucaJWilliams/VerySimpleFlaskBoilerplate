from flask import Flask, render_template
from app.extensions import db
from app.models import *

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('base.html')

# Safe global method to add items to the database
def addToDB(item):
    # Attempt to add item to database
    try:
        db.session.add(item)    
    # If an error occurs, do not add the item and log the error
    except:
        print("Adding to database failed.")
        return False

    # Attempt to save database changes
    try:
        db.session.commit()
    # Do not add data if it would cause an error
    except:
        print("Data not entered as it would break integrity.")
    print(f"{item} added to database.")
def removeFromDB(item):
    # Attempt to remove item from database
    try:
        db.session.delete(item)     
    # If an error occurs, do not remove the item and log the error
    except:
        print("Removing from database failed.")
        return False
     
    try:
        db.session.commit()
    except:
        print("Data not entered as it would break integrity.")
    print(f"{item} removed from database.")


if __name__ == "__main__":
    app.run()