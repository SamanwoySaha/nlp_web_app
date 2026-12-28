from flask import Flask, render_template, request, redirect
from db import Database
import api

app = Flask(__name__)

dbo = Database()

@app.route('/')
def index():
    return render_template("login.html")

@app.route('/register')
def register():
    return render_template("register.html")

@app.route('/perform_registration', methods=['post'])
def perform_registration():
    name = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')

    response = dbo.insert(name, email, password)

    if response:
        return render_template("login.html", message="Registration Successful. Kindly login to proceed.")
    else:
        return render_template("register.html", message="Email already exists.")

@app.route('/perform_login', methods=['post'])
def perform_login():
    email = request.form.get('email')
    password = request.form.get('password')

    response = dbo.search(email, password)

    if response:
        return redirect('/profile')
    else:
        return render_template("login.html", message='Incorrect email/password')

@app.route("/profile")
def profile():
    return render_template('profile.html')

@app.route("/sentiment_analysis")
def sentiment_analysis():
    return render_template('sentiment_analysis.html')

@app.route('/perform_sentiment_analysis', methods=['post'])
def perform_sentiment_analysis():
    text = request.form.get('text')
    response = api.sentiment_analysis(text)
    return render_template('sentiment_analysis.html', response=response)

app.run(debug=True)