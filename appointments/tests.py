from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import date, timedelta

from appointments.models import Doctor, Appointment, Patient

class HospitalPortalTestCase(TestCase):
    def setUp(self):
        # Create a doctor
        self.doctor = Doctor.objects.create(
            name="Sarah Jenkins",
            department="Cardiology",
            specialization="Consultant Cardiologist",
            consultation_fee=150.00,
            available_days="Monday, Wednesday, Friday",
            is_active=True
        )
        
        # Create a user and patient profile
        self.user = User.objects.create_user(
            username="patient1",
            password="password123",
            first_name="John",
            last_name="Doe",
            email="john@example.com"
        )
        self.patient = Patient.objects.create(
            user=self.user,
            phone="1234567890"
        )

    def test_doctor_creation(self):
        self.assertEqual(str(self.doctor), "Dr. Sarah Jenkins (Cardiology)")
        self.assertTrue(self.doctor.is_active)

    def test_duplicate_booking_prevention(self):
        booking_date = date.today() + timedelta(days=1)
        time_slot = "09:00 AM - 10:00 AM"

        # Create first appointment
        Appointment.objects.create(
            patient_name="John Doe",
            patient_phone="1234567890",
            doctor=self.doctor,
            appointment_date=booking_date,
            time_slot=time_slot,
            reason="Checkup",
            patient_user=self.user
        )

        # Attempting to create duplicate booking should raise IntegrityError
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            Appointment.objects.create(
                patient_name="Jane Smith",
                patient_phone="9876543210",
                doctor=self.doctor,
                appointment_date=booking_date,
                time_slot=time_slot,
                reason="Routine check",
                patient_user=None
            )

    def test_doctor_list_view(self):
        response = self.client.get(reverse('doctor_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dr. Sarah Jenkins")

    def test_doctor_list_filter(self):
        response = self.client.get(reverse('doctor_list') + '?dept=Cardiology')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dr. Sarah Jenkins")

        response = self.client.get(reverse('doctor_list') + '?dept=Pediatrics')
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Dr. Sarah Jenkins")
