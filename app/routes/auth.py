from flask import Blueprint, request, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.forms import RegisterForm, LoginForm
from app.models import User
from app.extenshions import db, login_manager
from werkzeug.security import generate_password_hash, check_password_hash





auth = Blueprint('auth', __name__)



@auth.route("/register", methods = ['GET', 'POST'])
def register():
    form = RegisterForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            if User.query.filter_by(username = form.username.data).first():
                flash('Username already exists', 'danger')
                return redirect(url_for('auth.register'))
            
            if User.query.filter_by(email = form.email.data).first():
                flash("Email already exists", 'danger')
                return redirect(url_for('auth.register'))
            
            if form.password.data != form.confirm_password.data:
                flash('Passwords do not match', 'danger')
                return redirect(url_for('auth.register'))
            
            hashed_password = generate_password_hash(form.password.data)
            new_user = User(username = form.username.data, email = form.email.data, password = hashed_password, role = form.role.data)
            db.session.add(new_user)
            db.session.commit()
            flash('Registration successful', 'success')
            return redirect(url_for('auth.login'))
    return render_template('register.html', form = form)



@auth.route("/login", methods = ['GET', 'POST'])
def login():
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user = User.query.filter_by(email = form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                flash('Login successful', 'success')
                return redirect(url_for('main.index'))
            else:
                flash('Invalid email or password', 'danger')
    return render_template('login.html', form = form)



@auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You LogOut Successfully", "info")
    return redirect(url_for('auth.login'))

