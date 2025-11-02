from flask import Blueprint, request, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.forms import RegisterForm, LoginForm
from app.models import *
from app.extenshions import db, login_manager



main = Blueprint("main", __name__)



@main.route("/save_data")
def save_data():
    # Create departments
    dept1 = Department(name="Computer Science", location="Nairobi")
    dept2 = Department(name="Mathematics", location="Nairobi")

    skill1 = LearningSkills(name="Python", description="Learn Python Daily")
    skill2 = LearningSkills(name="Mathematics", description="Learn Mathematics Daily")

    db.session.add_all([dept1, dept2, skill1, skill2])
    db.session.commit()  # commit so we can use them below

    student = Student(
        firstname="John",
        lastname="Doe",
        email="razzaqzain003@gmail.com",
        phone="03470286190",
        semester=3,
        section="A",
        department_id=dept1.id,
        learning_skills_id=skill1.id,
        user_id=current_user.id
    )

    student1 = Student(
        firstname="Husnain",
        lastname="Razzaq",
        email="husnain@gmail.com",
        phone="03470286190",
        semester=3,
        section="A",
        department_id=dept2.id,
        learning_skills_id=skill2.id,
        user_id=current_user.id  # ✅ pass user object
    )

    # Add students
    db.session.add_all([student, student1])
    db.session.commit()

    print("Data were added successfully.")
    return "✅ Data were added successfully!"



@main.route("/")
def index():
    return render_template("index.html")




@main.route('/view_student', methods = ['GET', 'POST'])
def view_student():
    students = Student.query.all()
    return render_template("view.html", students)


@main.route("/departments", methods = ["GET", "POST"])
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




@main.route("/add_student", methods = ["GET", "POST"])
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

        if User.query.filter_by(id=user_id).first() is None:
            flash("User not found", "danger")
            return redirect(url_for('main.add_student'))
        
        if User.query.filter_by(email = email).first():
            flash("Email Already Exists", "danger")
            return redirect(url_for('main.add_student'))
        
        if User.query.filter_by(phone = phone).first():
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
    


@main.route("/filter_student", methods = ["GET", "POST"])
def filter_student():
    return render_template("filter.html")

