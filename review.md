# 🏥 CarePulse - Hospital Appointment Management Portal

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Django](https://img.shields.io/badge/Django-6.x-success)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey)

---

# 📌 Project Overview

CarePulse is a modern Hospital Appointment Management Portal developed using Django.

The system allows:

- Patients to register and book appointments
- Doctors to manage appointments
- Admin to monitor appointments
- Generate Medical Reports
- Generate Prescriptions
- Search Doctors
- Department Filtering
- Dashboard Analytics

---

# 🚀 Features

## Patient

- Register/Login
- Search Doctors
- Book Appointment
- Cancel Appointment
- View Appointment Status
- View Medical Reports
- Download Prescription

---

## Doctor

- View Assigned Appointments
- Update Appointment Status
- Write Diagnosis
- Add Prescription
- Complete Consultation

---

## Admin

- Dashboard Statistics
- Search Patients
- Search Doctors
- Filter Appointments
- Approve Appointment
- Cancel Appointment
- Complete Appointment
- Generate Reports
- View Analytics

---

# 🏥 Departments

The project contains 6 Departments.

1. Cardiology ❤️
2. Neurology 🧠
3. Orthopedics 🦴
4. Pediatrics 👶
5. Dermatology 🌸
6. General Medicine 🩺

---

# 👨‍⚕️ Doctors

Add 12–15 doctors.

Example

| Doctor | Department |
|---------|------------|
| Dr. Aria Sterling | Neurology |
| Dr. Sophia Carter | Cardiology |
| Dr. Ethan Brooks | Orthopedics |
| Dr. Amelia White | Pediatrics |
| Dr. Liam Wilson | Dermatology |
| Dr. Noah Clark | General Medicine |
| Dr. Olivia Brown | Cardiology |
| Dr. Mason Taylor | Neurology |
| Dr. Isabella Hall | Orthopedics |
| Dr. Lucas Walker | Pediatrics |
| Dr. Mia Evans | Dermatology |
| Dr. James Harris | General Medicine |
| Dr. Emily Scott | Cardiology |
| Dr. Benjamin Green | Neurology |
| Dr. Charlotte King | Orthopedics |

---

# 💻 Technologies Used

Python

Django

HTML5

CSS3

Bootstrap 5

JavaScript

SQLite3

Font Awesome

---

# 📂 Project Structure

```
HospitalPortal/

appointments/

templates/

static/

staticfiles/

media/

db.sqlite3

manage.py

requirements.txt
```

---

# ⚙ Installation

Clone repository

```
git clone repository_url
```

Create Virtual Environment

```
python -m venv venv
```

Activate

Windows

```
venv\Scripts\activate
```

Install

```
pip install -r requirements.txt
```

Run migrations

```
python manage.py makemigrations

python manage.py migrate
```

Create Superuser

```
python manage.py createsuperuser
```

Run server

```
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

# 🔑 Admin Login

```
http://127.0.0.1:8000/admin/
```

Login using superuser credentials.

---

# 📊 Admin Dashboard

Dashboard contains

- Total Bookings
- Pending
- Confirmed
- Completed
- Cancelled
- Patient Search
- Doctor Search
- Status Filter

---

# 🩺 Medical Report

Doctor can

- Add Diagnosis

- Add Prescription

- Upload Report

Patient can

- View Report

- Download Report

---

# 🎨 UI Features

Glassmorphism

Gradient Cards

Dark Theme

Animated Buttons

Responsive Navbar

Professional Dashboard

Modern Tables

Search Filters

Hover Effects

Bootstrap Icons

---

# 🛠 Common Errors and Solutions

---

## 1. TemplateSyntaxError

Error

```
Could not parse the remainder:

'=='PENDING''

from

'status_filter=='PENDING''
```

Cause

Wrong Django template syntax.

Wrong

```django
{% if status_filter=='PENDING' %}
```

Correct

```django
{% if status_filter == 'PENDING' %}
```

Do this everywhere.

Search

```
Ctrl + Shift + F
```

Search

```
status_filter==
```

Replace

```
status_filter ==
```

---

Search

```
app.status==
```

Replace

```
app.status ==
```

---

Search

```
status==
```

Replace

```
status ==
```

Restart server

```
python manage.py runserver
```

---

## 2. Login Page Not Opening

Error

```
ERR_CONNECTION_REFUSED
```

Cause

Django server is not running.

Solution

```
python manage.py runserver
```

---

## 3. No Reverse Match

Check

```
urls.py
```

Verify URL names match templates.

---

## 4. Template Does Not Exist

Ensure

```
appointments/

templates/

appointments/

dashboard.html
```

is present.

---

## 5. Static Files Not Loading

Run

```
python manage.py collectstatic
```

Check

```
STATIC_URL

STATICFILES_DIRS

STATIC_ROOT
```

---

## 6. Images Not Loading

Configure

```
MEDIA_URL

MEDIA_ROOT
```

in settings.py.

---

## 7. Database Error

Run

```
python manage.py makemigrations

python manage.py migrate
```

---

## 8. Superuser Missing

Run

```
python manage.py createsuperuser
```

---

## 9. Doctor Not Showing

Login Admin

Create Doctor

Assign Department

Assign User

Save

---

## 10. Appointments Not Showing

Check

Appointment table

Doctor table

Foreign Keys

Status values

---

# ✅ Final Checklist

✔ No TemplateSyntaxError

✔ No URL Errors

✔ No Static File Errors

✔ Login Working

✔ Register Working

✔ Doctor Dashboard Working

✔ Patient Dashboard Working

✔ Admin Dashboard Working

✔ Appointment Booking Working

✔ Appointment Status Working

✔ Medical Report Working

✔ Prescription Working

✔ Search Working

✔ Department Filter Working

✔ Bootstrap Working

✔ CSS Working

✔ Responsive Design

✔ SQLite Connected

✔ Migrations Applied

✔ Superuser Created

✔ Static Files Loaded

✔ Media Files Loaded

✔ Project Ready for Deployment

---

# 📌 Future Enhancements

Payment Gateway

Email Notifications

SMS Alerts

Video Consultation

AI Disease Prediction

Online Reports

Doctor Ratings

Appointment Reminder

Hospital Analytics

---

# 👩‍💻 Developed By

Bhukya Haasini

B.Tech - Artificial Intelligence & Data Science

Velagapudi Ramakrishna Siddhartha Engineering College

CarePulse Hospital Appointment Management Portal

2026