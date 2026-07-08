from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list_view, name='doctor_list'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('book/', views.book_appointment_view, name='book_appointment'),
    path('api/booked-slots/', views.get_booked_slots, name='get_booked_slots'),
    path('dashboard/', views.patient_dashboard_view, name='patient_dashboard'),
    path('cancel/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin/update-status/<int:appointment_id>/', views.update_appointment_status, name='update_appointment_status'),
    path('admin/report/<int:appointment_id>/', views.manage_medical_report, name='manage_medical_report'),
    path('report/<int:appointment_id>/', views.view_medical_report, name='view_medical_report'),
]
