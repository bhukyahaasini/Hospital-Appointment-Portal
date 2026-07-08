# 🏥 Hospital & Patient Appointment Management Portal

> **A modern, responsive Hospital Management System built with Django (MVT), HTML5, CSS3, JavaScript, Bootstrap 5, SQLite, and Django ORM.**
> Designed to simplify doctor scheduling, patient appointment booking, and hospital administration with a secure and user-friendly interface.

---

## 📌 Project Overview

The **Hospital & Patient Appointment Management Portal** is a web-based healthcare management application that enables hospitals to efficiently manage doctors, patients, appointments, and consultation records.

Patients can browse doctors by department, schedule appointments, and track consultation status, while doctors and administrators can efficiently manage appointments and update patient records.

This project follows the **Django MVT (Model-View-Template)** architecture and implements secure authentication, database management, responsive UI, and cloud deployment readiness.

---

# 🎯 Objectives

* Simplify appointment booking for patients.
* Enable hospitals to manage doctor schedules efficiently.
* Prevent duplicate appointment bookings.
* Provide appointment status tracking.
* Offer separate workflows for patients, doctors, and administrators.
* Ensure secure data handling with Django security features.
* Support deployment on Render Free Tier.

---

# 🚀 Features

## 👨‍⚕️ Doctor Management

* View all available doctors
* Department-wise categorization
* Doctor specialization details
* Consultation fee display
* Available working days
* Active/Inactive doctor status

---

## 👤 Patient Features

* Browse doctors
* Search doctors
* Filter doctors by department
* Book appointments
* View upcoming appointments
* View completed appointments
* Track appointment status

---

## 📅 Appointment Management

* Book appointment
* Choose consultation date
* Select available time slot
* Prevent duplicate bookings
* Appointment confirmation workflow
* Appointment cancellation
* Appointment completion tracking

---

## 👨‍💼 Administrator Features

* Manage doctors
* Confirm appointments
* Cancel appointments
* Update appointment status
* View all appointments
* Manage hospital schedules

---

# 💻 Technology Stack

| Category       | Technology            |
| -------------- | --------------------- |
| Backend        | Django                |
| Architecture   | Django MVT            |
| Database       | SQLite                |
| ORM            | Django ORM            |
| Frontend       | HTML5                 |
| Styling        | CSS3                  |
| Framework      | Bootstrap 5           |
| Scripting      | JavaScript            |
| Authentication | Django Authentication |
| Static Files   | WhiteNoise            |
| Server         | Gunicorn              |
| Deployment     | Render                |

---

# 📂 Project Structure

```text
Hospital-Appointment-Portal/
│
├── hospital_portal/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── appointments/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── templates/
│
├── static/
│
├── media/
│
├── create_superuser.py
├── render.yaml
├── requirements.txt
├── manage.py
└── README.md
```

---

# 🎨 Frontend Features

Built using:

* HTML5
* CSS3
* Bootstrap 5
* JavaScript

### Responsive User Interface

* Mobile-friendly layout
* Bootstrap Cards
* Bootstrap Alerts
* Bootstrap Badges
* Bootstrap Modals
* Responsive Navigation
* Modern Dashboard

---

## 🔍 Dynamic Doctor Filter

JavaScript-powered instant filtering without page reload.

Supported Departments:

* ❤️ Cardiology
* 👶 Pediatrics
* 🦴 Orthopedics
* 🧠 Neurology

---

## 📅 Interactive Appointment Slot Selector

Users can:

* Select appointment date
* Choose available time slots
* View booked slots
* View available slots
* Prevent selecting occupied slots

---

## 🏷 Appointment Status Badges

| Status    | Bootstrap Badge      |
| --------- | -------------------- |
| Pending   | `badge bg-warning`   |
| Confirmed | `badge bg-success`   |
| Completed | `badge bg-secondary` |
| Cancelled | `badge bg-danger`    |

---

# ⚙ Backend Features

Built using Django MVT Architecture.

## Models

* Doctor
* Patient
* Appointment
* MedicalReport

---

## Views

### DoctorListView

Features:

* Display all doctors
* Search doctors
* Department filtering

---

### AppointmentCreateView

Responsibilities:

* Appointment booking
* Form validation
* Duplicate booking prevention
* Success messages

---

### PatientDashboardView

Displays:

* Upcoming appointments
* Appointment history
* Appointment status

---

### AdminStatusUpdateView

Allows administrators to:

* Confirm appointments
* Cancel appointments
* Complete appointments

---

# 🔐 Security Features

* Django Authentication
* Session Management
* CSRF Protection (`{% csrf_token %}`)
* Server-side Form Validation
* Duplicate Booking Prevention
* SQL Injection Protection via Django ORM
* XSS Protection
* Secure Middleware Configuration

---

# 🛢 Database Schema

## Doctor Model

| Field            | Type         |
| ---------------- | ------------ |
| name             | CharField    |
| department       | ChoiceField  |
| specialization   | CharField    |
| consultation_fee | DecimalField |
| available_days   | CharField    |
| is_active        | BooleanField |

---

## Appointment Model

| Field            | Type          |
| ---------------- | ------------- |
| patient_name     | CharField     |
| patient_phone    | CharField     |
| doctor           | ForeignKey    |
| appointment_date | DateField     |
| time_slot        | CharField     |
| reason           | TextField     |
| status           | ChoiceField   |
| created_at       | DateTimeField |

---

### Duplicate Booking Prevention

```python
class Meta:
    unique_together = ['doctor', 'appointment_date', 'time_slot']
```

Only one appointment can exist for a doctor in the same time slot.

---

# 📷 Application Workflow

```text
Patient
   │
   ▼
Browse Doctors
   │
   ▼
Filter by Department
   │
   ▼
Select Doctor
   │
   ▼
Choose Date & Time
   │
   ▼
Book Appointment
   │
   ▼
Validation
   │
   ▼
Appointment Created
   │
   ▼
Admin Reviews
   │
   ▼
Confirmed / Cancelled
   │
   ▼
Patient Dashboard
```

---

# 🧩 Django Models

```text
Doctor
   │
   │ One-to-Many
   ▼
Appointment
   │
   ▼
MedicalReport
```

---

# ⚙ Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/hospital-appointment-portal.git
```

---

## 2. Navigate to Project

```bash
cd hospital-appointment-portal
```

---

## 3. Create Virtual Environment

Windows

```bash
python -m venv venv
```

Linux / macOS

```bash
python3 -m venv venv
```

---

## 4. Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7. Create Superuser

```bash
python manage.py createsuperuser
```

Or use:

```bash
python create_superuser.py
```

---

## 8. Run Development Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

# 🌐 Render Deployment (512MB Free Tier)

This project is optimized for deployment on **Render Free Tier**.

## Production Configuration

### settings.py

* WhiteNoise Static Files
* Compressed Manifest Storage
* CSRF Trusted Origins
* Environment Variables
* DEBUG via Render Environment

---

## render.yaml

The project includes:

* Automatic migrations
* Static collection
* Automatic admin creation
* Gunicorn configuration
* Memory optimization

```yaml
WEB_CONCURRENCY: 2
```

This keeps the application under Render's **512MB RAM** limit.

---

# 👤 Automatic Superuser

The project includes:

```text
create_superuser.py
```

Purpose:

* Automatically creates admin account
* Useful because Render's SQLite storage is ephemeral
* Eliminates manual SSH access
* Uses environment variables

Default Credentials

```text
Username : admin
Email    : admin@hospital.com
Password : admin123
```

> **⚠️ Important:** Change these credentials in production by setting the environment variables `ADMIN_USERNAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` in Render.

---

# 📦 Required Packages

```text
Django
gunicorn
whitenoise
Pillow
```

Install with:

```bash
pip install -r requirements.txt
```

---

# 🧪 Testing Checklist

* Doctor listing
* Department filtering
* Search functionality
* Appointment booking
* Duplicate booking prevention
* Appointment confirmation
* Appointment cancellation
* Dashboard updates
* Authentication
* CSRF protection
* Admin operations

---

# 📈 Future Enhancements

* Online payment integration
* Email appointment notifications
* SMS reminders
* Video consultation
* Electronic Medical Records (EMR)
* Doctor availability calendar
* Patient profile management
* Prescription upload
* Medical history tracking
* AI-powered symptom checker
* Chatbot support
* Analytics dashboard

---

# 🎓 Learning Outcomes

This project demonstrates practical experience with:

* Django MVT Architecture
* Django ORM
* Authentication & Authorization
* CRUD Operations
* Bootstrap 5
* JavaScript DOM Manipulation
* Responsive Web Design
* Database Relationships
* Cloud Deployment
* WhiteNoise Static File Management
* Gunicorn Server Configuration
* Render Deployment
* Secure Web Development

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# 📄 License

This project is developed for educational and academic purposes. You may use, modify, and extend it for learning and personal projects.

---

# 👩‍💻 Author

**Haasini Bhukya**

Computer Science & Engineering Student
Velagapudi Ramakrishna Siddhartha Engineering College (VRSEC)

---

# ⭐ If you found this project helpful

Please consider giving the repository a **⭐ Star** to support the project and help others discover it.

---

## 📸 Suggested Screenshots for GitHub

Add screenshots in the following order for a professional repository presentation:

1. Home Page
2. Doctor Listing
3. Department Filter
4. Appointment Booking Form
5. Patient Dashboard
6. Admin Dashboard
7. Appointment Status Page
8. Mobile Responsive View

---

## 🚀 Ready for Deployment

✔ Django MVT Architecture
✔ Bootstrap 5 Responsive UI
✔ Django ORM Integration
✔ SQLite Database
✔ WhiteNoise Static Files
✔ Gunicorn Configuration
✔ Render Free Tier Optimized (512MB)
✔ Automatic Superuser Creation
✔ CSRF Protection
✔ Production Ready Configuration

