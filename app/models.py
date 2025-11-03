from app.extenshions import db
from flask_login import UserMixin
from datetime import datetime


class User(db.Model, UserMixin):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='student')

    # One-to-many (User → Student)
    students = db.relationship('Student', backref='user', lazy=True)

    def __repr__(self):
        return f"<User {self.username}>"


class Department(db.Model):
    __tablename__ = 'departments'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)

    # One-to-many (Department → Student)
    students = db.relationship('Student', backref='department', lazy=True)

    def __repr__(self):
        return f"<Department {self.name}>"


class LearningSkills(db.Model):
    __tablename__ = 'learning_skills'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=False)

    # One-to-many (LearningSkills → Student)
    students = db.relationship('Student', backref='learning_skill', lazy=True)

    def __repr__(self):
        return f"<LearningSkill {self.name}>"


class Student(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(50), nullable=False)
    lastname = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    section = db.Column(db.String(20), nullable=False)
    submit_date = db.Column(db.Date, default=datetime.utcnow, nullable=False, server_default=str(datetime.utcnow().date()))

    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    learning_skills_id = db.Column(db.Integer, db.ForeignKey('learning_skills.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f"<Student {self.firstname} {self.lastname}>"
