from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    DEPARTMENTS = [
        ('CARDIO', '❤️ Cardiology'),
        ('PEDIA', '👶 Pediatrics'),
        ('ORTHO', '🦴 Orthopedics'),
        ('NEURO', '🧠 Neurology'),
        ('DERMA', '🌿 Dermatology'),
        ('GENERAL', '🩺 General Medicine'),
    ]

    name = models.CharField(max_length=100)
    department = models.CharField(max_length=50, choices=DEPARTMENTS)
    specialization = models.CharField(max_length=150)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    available_days = models.CharField(max_length=200, help_text="Comma-separated working days, e.g. Monday, Wednesday, Friday")
    is_active = models.BooleanField(default=True)
    image = models.ImageField(upload_to='doctors/', blank=True, null=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.department})"

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    patient_name = models.CharField(max_length=100)
    patient_phone = models.CharField(max_length=15)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=50)
    reason = models.TextField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Optional relation to a User to support patient accounts
    patient_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments')

    class Meta:
        unique_together = ['doctor', 'appointment_date', 'time_slot']

    def __str__(self):
        return f"{self.patient_name} - {self.doctor} - {self.appointment_date} at {self.time_slot}"

class MedicalReport(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='medical_report')
    diagnosis = models.TextField()
    prescription = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report for Appointment #{self.appointment.id} - {self.appointment.patient_name}"
