from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from datetime import datetime

from .models import Doctor, Appointment, MedicalReport, Patient
from .forms import PatientSignupForm, AppointmentForm, MedicalReportForm

def is_admin(user):
    return user.is_superuser or user.is_staff

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('patient_dashboard')
    if request.method == 'POST':
        form = PatientSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome {user.first_name}! Your account has been created.")
            return redirect('patient_dashboard')
    else:
        form = PatientSignupForm()
    return render(request, 'appointments/signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        if is_admin(request.user):
            return redirect('admin_dashboard')
        return redirect('patient_dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if is_admin(user):
                    messages.success(request, f"Welcome back Admin {user.username}!")
                    return redirect('admin_dashboard')
                messages.success(request, f"Welcome back {user.first_name}!")
                return redirect('patient_dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'appointments/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('doctor_list')

# Browse & Search Doctors
def doctor_list_view(request):
    query = request.GET.get('q', '')
    department = request.GET.get('dept', '')
    
    doctors = Doctor.objects.filter(is_active=True)
    
    if query:
        doctors = doctors.filter(
            Q(name__icontains=query) | Q(specialization__icontains=query)
        )
    if department:
        doctors = doctors.filter(department=department)
        
    context = {
        'doctors': doctors,
        'query': query,
        'department': department,
        'departments': Doctor.DEPARTMENTS,
    }
    
    # Support AJAX search & filter
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render(request, 'appointments/includes/doctor_cards.html', context)
        return html
        
    return render(request, 'appointments/doctor_list.html', context)

# Book Appointment
@login_required
def book_appointment_view(request):
    selected_doctor_id = request.GET.get('doctor')
    initial_data = {}
    
    # Pre-fill patient details from logged-in user
    patient_profile = getattr(request.user, 'patient_profile', None)
    initial_data['patient_name'] = f"{request.user.first_name} {request.user.last_name}"
    initial_data['patient_phone'] = patient_profile.phone if patient_profile else ""
    
    if selected_doctor_id:
        doctor = get_object_or_404(Doctor, id=selected_doctor_id)
        initial_data['doctor'] = doctor

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient_user = request.user
            appointment.save()
            messages.success(request, f"Appointment successfully booked for {appointment.appointment_date} at {appointment.time_slot}!")
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm(initial=initial_data)

    doctors = Doctor.objects.filter(is_active=True)
    context = {
        'form': form,
        'doctors': doctors,
        'selected_doctor_id': selected_doctor_id,
    }
    return render(request, 'appointments/book_appointment.html', context)

# AJAX endpoint to get booked slots for a specific doctor and date
def get_booked_slots(request):
    doctor_id = request.GET.get('doctor_id')
    date_str = request.GET.get('date')
    
    if not doctor_id or not date_str:
        return JsonResponse({'error': 'Missing parameters'}, status=400)
        
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        # Find appointments for this doctor on this date that are not cancelled
        booked_appointments = Appointment.objects.filter(
            doctor_id=doctor_id,
            appointment_date=date_obj
        ).exclude(status='CANCELLED')
        
        booked_slots = [app.time_slot for app in booked_appointments]
        return JsonResponse({'booked_slots': booked_slots})
    except ValueError:
        return JsonResponse({'error': 'Invalid date format'}, status=400)

# Patient Dashboard
@login_required
def patient_dashboard_view(request):
    if is_admin(request.user):
        return redirect('admin_dashboard')
        
    appointments = Appointment.objects.filter(patient_user=request.user).order_by('-appointment_date', '-created_at')
    
    upcoming = appointments.filter(appointment_date__gte=datetime.today().date()).exclude(status='CANCELLED')
    history = appointments.filter(Q(appointment_date__lt=datetime.today().date()) | Q(status='CANCELLED'))
    
    context = {
        'upcoming': upcoming,
        'history': history,
        'appointments': appointments,
    }
    return render(request, 'appointments/dashboard.html', context)

# Patient Appointment Cancellation
@login_required
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    # Check permission (must be the owner or admin)
    if appointment.patient_user != request.user and not is_admin(request.user):
        messages.error(request, "You are not authorized to cancel this appointment.")
        return redirect('patient_dashboard')
        
    if appointment.status in ['PENDING', 'CONFIRMED']:
        appointment.status = 'CANCELLED'
        appointment.save()
        messages.success(request, "Your appointment has been successfully cancelled.")
    else:
        messages.error(request, "This appointment cannot be cancelled at this stage.")
        
    if is_admin(request.user):
        return redirect('admin_dashboard')
    return redirect('patient_dashboard')

# Admin Dashboard
@user_passes_test(is_admin)
def admin_dashboard_view(request):
    status_filter = request.GET.get('status', '')
    query = request.GET.get('q', '')
    
    appointments = Appointment.objects.all().order_by('-appointment_date', '-created_at')
    
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    if query:
        appointments = appointments.filter(
            Q(patient_name__icontains=query) |
            Q(patient_phone__icontains=query) |
            Q(doctor__name__icontains=query)
        )
        
    # Generate statistics for admin dashboard
    stats = {
        'total': Appointment.objects.count(),
        'pending': Appointment.objects.filter(status='PENDING').count(),
        'confirmed': Appointment.objects.filter(status='CONFIRMED').count(),
        'completed': Appointment.objects.filter(status='COMPLETED').count(),
        'cancelled': Appointment.objects.filter(status='CANCELLED').count(),
    }
    
    context = {
        'appointments': appointments,
        'stats': stats,
        'status_filter': status_filter,
        'query': query,
    }
    return render(request, 'appointments/admin_dashboard.html', context)

# Admin Status Update View
@user_passes_test(is_admin)
def update_appointment_status(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Appointment.STATUS_CHOICES):
            appointment.status = new_status
            appointment.save()
            messages.success(request, f"Appointment status updated to '{appointment.get_status_display()}' successfully.")
        else:
            messages.error(request, "Invalid status selection.")
    return redirect('admin_dashboard')

# Admin add/edit Medical Report
@user_passes_test(is_admin)
def manage_medical_report(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    report = getattr(appointment, 'medical_report', None)
    
    if request.method == 'POST':
        form = MedicalReportForm(request.POST, instance=report)
        if form.is_valid():
            report = form.save(commit=False)
            report.appointment = appointment
            report.save()
            
            # Automatically set status to COMPLETED if it wasn't already
            if appointment.status != 'COMPLETED':
                appointment.status = 'COMPLETED'
                appointment.save()
                
            messages.success(request, "Medical report saved and appointment marked as completed.")
            return redirect('admin_dashboard')
    else:
        form = MedicalReportForm(instance=report)
        
    context = {
        'form': form,
        'appointment': appointment,
        'report': report,
    }
    return render(request, 'appointments/manage_medical_report.html', context)

# View Medical Report (available for logged in patient and admin)
@login_required
def view_medical_report(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    # Check permissions
    if appointment.patient_user != request.user and not is_admin(request.user):
        messages.error(request, "Access denied.")
        return redirect('patient_dashboard')
        
    report = getattr(appointment, 'medical_report', None)
    if not report:
        messages.warning(request, "No medical report has been generated for this appointment.")
        if is_admin(request.user):
            return redirect('admin_dashboard')
        return redirect('patient_dashboard')
        
    context = {
        'appointment': appointment,
        'report': report,
    }
    return render(request, 'appointments/view_medical_report.html', context)
