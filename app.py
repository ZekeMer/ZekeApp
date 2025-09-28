from flask import Flask, render_template
from datetime import datetime
import random

app = Flask(__name__)

@app.route("/")
def home():
    now = datetime.now()
    current_year = now.year
    current_month = now.strftime("%B") # "September"
    return render_template("index.html", year=current_year, month=current_month) 

# new route to DH.html 

@app.route("/dh")
def DHpage():
    randomNumber = random.randint(2, 24) 
    return render_template("DH.html", num = randomNumber)
