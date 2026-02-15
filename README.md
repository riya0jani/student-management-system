# Student Management System (Django)

A web-based **Student Management System** built with **Python Django** to record, manage, and track student details and their achievements.

## Features mapped to the question paper
- Student CRUD (Add / List / Detail with achievements / Update / Delete)
- Achievement CRUD (Add / Update / Delete)
- Achievement Status workflow: **Pending / Approved / Rejected**
- Category management (Admin)
- File upload for proof documents/images
- **User Authentication (Bonus):** Login required for all actions

## Tech
- Django + SQLite (default)
- Bootstrap 5 UI (CDN)

## Quick start
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Notes
- Proof uploads go to `media/proofs/`
- Admin: http://127.0.0.1:8000/admin/

---

## DBT Project Linking (SQL + NoSQL)

This repository also includes a **DBT Bridge** that connects to your existing DBT databases:

- MySQL database: `dbt_student_db`
- MongoDB database: `dbt_student_mongo`

### 1) Create `.env`
Copy `.env.example` to `.env` and update credentials if needed.

### 2) Install extra drivers
```bash
pip install -r requirements.txt
```

### 3) Run Django
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 4) View DBT Bridge pages
- `/dbt/` (menu page)
- `/dbt/mysql/students/` (MySQL view + aggregates)
- `/dbt/mongo/students/` (Mongo view + aggregates)

### 5) Sync Django Students into DBT databases (optional)
```bash
python manage.py sync_students
```

### 6) Run your original menu-driven programs (CLI)
```bash
python manage.py run_mysql_menu
python manage.py run_mongo_menu
```
