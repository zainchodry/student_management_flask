from flask import Blueprint, request, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.forms import RegisterForm, LoginForm
from app.models import *
from app.extenshions import db, login_manager
from sqlalchemy import or_



main = Blueprint("main", __name__)



@main.route("/")
@login_required
def index():
    return render_template("index.html")




@main.route('/view_student', methods = ['GET', 'POST'])
@login_required
def view_student():
    students = Student.query.all()
    return render_template("view.html", students = students)


@main.route("/departments", methods = ["GET", "POST"])
@login_required
def add_departments():
    if current_user.role != 'admin':
        flash("Only Admin Can Add Departments", "info")
        return render_template(url_for('main.add_departments'))
    
    if request.method == 'POST':
        name = request.form['name']
        location = request.form['location']
        if not name or not location:
            flash("All fields are required", "danger")
            return redirect(url_for('main.add_departments'))
        
        department = Department(name=name, location=location)
        db.session.add(department)
        db.session.commit()
        flash("Department Added Successfully", "success")
        return redirect(url_for('main.add_departments'))
    return render_template("department.html")



@main.route("/skills", methods = ["GET", "POST"])
@login_required
def add_skills():
    if current_user.role != 'admin':
        flash("Onlu Admin Can Add Skills", "info")
        return redirect(url_for("main.add_skills"))
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        if not name or not description:
            flash("All fields are required", "danger")
            return redirect(url_for('main.add_skills')) 
        
        skill = LearningSkills(name=name, description=description)
        db.session.add(skill)
        db.session.commit()
        flash("Skill Added Successfully", "success")
    return render_template("skills.html",)




@main.route("/add_student", methods=["GET", "POST"])
@login_required
def add_student():
    departments = Department.query.all()
    learning_skills = LearningSkills.query.all()

    if request.method == 'POST':
        firstname = request.form['firstname']
        lastname = request.form['lastname']
        email = request.form['email']
        phone = request.form['phone']
        semester = request.form['semester']
        section = request.form['section']
        department_id = request.form['department']
        learning_skills_id = request.form['learning_skills']
        user_id = current_user.id

        if not firstname or not lastname or not email or not phone or not semester or not section or not department_id or not learning_skills_id:
            flash("All fields are required", "danger")
            return redirect(url_for('main.add_student'))
        
        if Student.query.filter_by(email=email).first():
            flash("Email Already Exists", "danger")
            return redirect(url_for('main.add_student'))
        
        if Student.query.filter_by(phone=phone).first():
            flash("Phone Already Exists", "danger")
            return redirect(url_for('main.add_student'))
        
        student = Student(
            firstname=firstname,
            lastname=lastname,
            email=email,
            phone=phone,
            semester=semester,
            section=section,
            department_id=department_id,
            learning_skills_id=learning_skills_id,
            user_id=user_id
        )

        db.session.add(student)
        db.session.commit()

        flash("Student Added Successfully", "success")
        return redirect(url_for('main.view_student'))
            
    return render_template("add.html", departments=departments, learning_skills=learning_skills)


@main.route("/edit_student/<int:id>", methods=["GET", "POST"])
@login_required
def edit_student(id):
    student = Student.query.get_or_404(id)
    departments = Department.query.all()
    learning_skills = LearningSkills.query.all()

    if request.method == 'POST':
        student.firstname = request.form['firstname']
        student.lastname = request.form['lastname']
        student.email = request.form['email']
        student.phone = request.form['phone']
        student.semester = request.form['semester']
        student.section = request.form['section']
        student.department_id = request.form['department']
        student.learning_skills_id = request.form['learning_skills']

        db.session.commit()
        flash("Student Updated Successfully", "success")
        return redirect(url_for('main.view_student'))

    return render_template(
        "edit.html",
        student=student,
        departments=departments,
        learning_skills=learning_skills
    )



@main.route("/delete_student/<int:id>", methods = ["GET", "POST"])
@login_required
def delete_student(id):
    student = Student.query.get_or_404(id)
    try:
        if student:
            db.session.delete(student)
            db.session.commit()
            flash("Student Deleted Successfully", "success")
            return redirect(url_for("main.view_student"))
        flash("Student Were Not Found", "danger")
        return redirect(url_for("main.view_student"))
    except:
        flash("Something Went Wrong", "danger")
        return redirect(url_for("main.view_student"))
    


@main.route("/filter_student", methods=["GET", "POST"])
@login_required
def filter_student():
    if request.method == "POST":
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()

        students = Student.query

        if name:
            students = students.filter(
                or_(
                    Student.firstname.ilike(f"%{name}%"),
                    Student.lastname.ilike(f"%{name}%")
                )
            )
        if email:
            students = students.filter(Student.email.ilike(f"%{email}%"))
        if phone:
            students = students.filter(Student.phone.ilike(f"%{phone}%"))

        students = students.all()  # important!

        return render_template("view.html", students=students)

    return render_template("filter.html")




    return render_template("filter.html")

