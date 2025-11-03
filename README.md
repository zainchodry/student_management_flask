# 🎓 Student Result Management System (Flask)

A simple Flask-based web application for managing students, authentication, and results.  
Includes CRUD operations, Bootstrap UI, and secure login system.

---

## 🚀 Features

- User registration & login (Flask-Login)
- Add, update, view, and delete student details
- Filter students by name, email, or phone
- Add skills with name & description
- Protected routes (login required)
- Beautiful UI using Bootstrap + custom CSS

---

## 🗂️ Project Structure

```
student_result_management/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── add_skill.html
│   │   ├── filter.html
│   │   ├── view.html
│   └── static/
│       └── style.css
│
├── instance/
│   └── config.py
│
├── venv/
│
├── requirements.txt
├── run.py
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone the repository
```bash
git clone https://github.com/zainchodry/student_management_flask.git
cd student_management_flask
```

### 2️⃣ Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate   # For Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Set up the database
```bash
flask shell
>>> from app import db
>>> db.create_all()
>>> exit()
```

### 5️⃣ Run the app
```bash
flask run
```

Now visit 👉 `http://127.0.0.1:5000` in your browser.

---

## 🔐 Authentication Routes

| Route | Method | Description |
|-------|---------|-------------|
| `/register` | GET/POST | Register a new user |
| `/login` | GET/POST | Login using email and password |
| `/logout` | GET | Logout current user |

---

## 🎓 Student Routes

| Route | Method | Description |
|-------|---------|-------------|
| `/add_student` | GET/POST | Add a new student |
| `/view_student` | GET | View all students |
| `/filter_student` | GET/POST | Filter students by name, email, or phone |
| `/add_skill` | GET/POST | Add a new skill for students |

---

## 🎨 Templates Overview

| Template | Description |
|-----------|--------------|
| `base.html` | Main layout (navbar, footer, etc.) |
| `login.html` | User login page |
| `register.html` | User registration page |
| `add_skill.html` | Form to add a new skill |
| `filter.html` | Student filter/search page |
| `view.html` | Display filtered student results |

---

## 🧠 Technologies Used

- Flask
- Flask-SQLAlchemy
- Flask-Login
- SQLite (default)
- Bootstrap 5
- HTML, CSS, JS

---

## 👨‍💻 Author

**Developer:** Zain Choudry (https://github.com/zainchodry))  
📧 Email: your_email@example.com  
💼 Project: Student Result Management System (Flask)

---