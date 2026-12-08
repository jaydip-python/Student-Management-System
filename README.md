
# Student Management System

A web-based Student Management System developed using Python and Django.

## Project Overview

This application helps users manage student records easily through a simple and user-friendly dashboard.

## Features

- Add new student records
- View all student records
- Search students by name
- Edit existing student information
- Delete student records with confirmation
- Django Admin Panel
- Responsive user interface

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap 5
- SQLite Database

## Project Structure

```text
Student-Management-System/
│
├── config/
├── home/
├── students/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jaydip-python/Student-Management-System.git
```

### 2. Open Project Folder

```bash
cd Student-Management-System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Requirements

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

http://127.0.0.1:8000/

## Developer

**Name:** Jaydip Meghnathi

**GitHub:** https://github.com/jaydip-python

## Project Status

Completed – Basic Student CRUD functionality implemented.

## Project Screenshots

### 1. Student Dashboard
![Student Dashboard](screenshots/dashboard.png)

### 2. Add Student
![Add Student](screenshots/add_student.png)

### 3. Edit Student
![Edit Student](screenshots/edit_student.png)

### 4. Student Records
![Student Records](screenshots/student_records.png)
