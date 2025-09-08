from app import app
from flask import render_template

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/owner_login')
def owner_login():
    return render_template('owner_login.html')

@app.route('/user_login')
def user_login():
    return render_template('user_login.html')

@app.route('/seller_login')
def seller_login():
    return render_template('seller_login.html')

@app.route('/maintenance_login')
def maintenance_login():
    return render_template('maintenance_login.html')

@app.route('/partner_login')
def partner_login():
    return render_template('partner_login.html')
