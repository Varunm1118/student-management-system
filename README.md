Student Management System (Django)

Project Overview

This is a simple full-stack web application built using Django and Django REST Framework.
It allows users to manage student records with CRUD operations.

Features

- Add Student
- View Students
- Delete Student
- REST API integration
- Simple frontend using HTML, CSS and JavaScript

Technologies Used

- Python
- Django
- Django REST Framework
- HTML
- CSS
- JavaScript
- SQLite

Project Structure

Student_Project
│
├── studentproject
├── students
├── templates
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore

Installation

Clone the repository

git clone https://github.com/YOUR_USERNAME/student-management-system.git

Navigate to project folder

cd Student_Project

Install dependencies

pip install -r requirements.txt

Run migrations

python manage.py migrate

Start the server

python manage.py runserver

Open in browser

http://127.0.0.1:8000

API Endpoints

GET /api/students/ → Get all students
POST /api/add/ → Add student
DELETE /api/delete/{id}/ → Delete student