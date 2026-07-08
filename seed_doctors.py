import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospital_portal.settings')
django.setup()

from appointments.models import Doctor

def seed():
    doctors_data = [
        # Cardiology
        {
            'name': 'Sarah Jenkins',
            'department': 'Cardiology',
            'specialization': 'Consultant Cardiologist & Heart Failure Specialist',
            'consultation_fee': 150.00,
            'available_days': 'Monday, Wednesday, Friday',
            'is_active': True
        },
        {
            'name': 'Marcus Vance',
            'department': 'Cardiology',
            'specialization': 'Interventional Cardiologist',
            'consultation_fee': 180.00,
            'available_days': 'Tuesday, Thursday',
            'is_active': True
        },
        # Pediatrics
        {
            'name': 'Elena Rostova',
            'department': 'Pediatrics',
            'specialization': 'General Pediatrician & Child Development Specialist',
            'consultation_fee': 100.00,
            'available_days': 'Monday, Tuesday, Thursday, Friday',
            'is_active': True
        },
        # Orthopedics
        {
            'name': 'Robert Chen',
            'department': 'Orthopedics',
            'specialization': 'Joint Replacement & Spine Surgery Expert',
            'consultation_fee': 130.00,
            'available_days': 'Wednesday, Thursday',
            'is_active': True
        },
        # Neurology
        {
            'name': 'Aria Sterling',
            'department': 'Neurology',
            'specialization': 'Clinical Neurologist & Brain Disorder Expert',
            'consultation_fee': 200.00,
            'available_days': 'Monday, Tuesday, Wednesday',
            'is_active': True
        }
    ]

    print("Seeding initial doctor database...")
    for data in doctors_data:
        doctor, created = Doctor.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"Successfully created doctor: Dr. {doctor.name}")
        else:
            print(f"Doctor already exists: Dr. {doctor.name}")
    print("Doctor seeding completed!")

if __name__ == '__main__':
    seed()
