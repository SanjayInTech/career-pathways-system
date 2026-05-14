# Career Pathways System

A Flask-based recruitment and placement management web application with three role-based access levels — Admin, Company (Partner), and Student (Candidate).

## Tech Stack

- **Backend:** Flask, SQLAlchemy, Flask-Login, Werkzeug
- **Frontend:** Jinja2 templates, Bootstrap 5
- **Database:** SQLite
- **Auth:** Session-based authentication with password hashing

## Features

- **Role-based dashboards:** Admin console, Company workspace, Student hub
- **Authentication & Authorization:** Login, registration, and route protection per role
- **Job Postings:** Companies can create, manage, and authorize job openings
- **Applications:** Students can browse openings and submit applications
- **CV Upload:** Students can upload resumes
- **Admin Moderation:** Verify partner registrations, oversee all activity
- **Shortlisting:** Companies can shortlist candidates

## Project Structure

```
career-pathways-system/
├── app.py                  # Entry point — Flask app runner
├── app_factory.py          # Application factory (create_app)
├── init_db.py              # Database initialiser + admin seed
├── models.py               # SQLAlchemy models
├── routes/
│   ├── gate.py             # Auth routes (login/register/logout)
│   ├── manager.py          # Admin dashboard routes
│   ├── partner.py          # Company dashboard routes
│   └── user_profile.py     # Student dashboard routes
├── templates/
│   ├── base.html           # Base layout
│   ├── gate/               # Login/register templates
│   ├── manager/            # Admin templates
│   ├── partner/            # Company templates
│   └── user_profile/       # Student templates
├── static/                 # Static assets
└── instance/               # SQLite database location
```

## Installation & Setup

```bash
# Install dependencies
pip install flask flask-sqlalchemy flask-login werkzeug

# Initialise the database and seed admin account
python init_db.py

# Run the application
python app.py
```

The app runs on **http://localhost:5000**.

### Default Admin Credentials

| Username    | Password      |
| ----------- | ------------- |
| root_admin  | root_pass_123 |

## Usage

1. **Admin** — log in with `root_admin` / `root_pass_123` to verify partner registrations and oversee all data.
2. **Company** — register as a partner, get verified by admin, then create job openings.
3. **Student** — register as a candidate, browse openings, submit applications, and upload a CV.
