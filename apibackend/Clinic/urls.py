from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView, UserProfileView,
    PatientListCreateView, PatientDetailView,
    DoctorListView,
    AppointmentListCreateView, AppointmentDetailView,
    MedicalRecordListCreateView, MedicalRecordDetailView,
    DashboardView
)

urlpatterns = [
    # Auth URLs
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('auth/profile/', UserProfileView.as_view(), name='profile'),
    
    # Dashboard
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    
    # Patient URLs
    path('patients/', PatientListCreateView.as_view(), name='patient-list'),
    path('patients/<int:pk>/', PatientDetailView.as_view(), name='patient-detail'),
    
    # Doctor URLs
    path('doctors/', DoctorListView.as_view(), name='doctor-list'),
    
    # Appointment URLs
    path('appointments/', AppointmentListCreateView.as_view(), name='appointment-list'),
    path('appointments/<int:pk>/', AppointmentDetailView.as_view(), name='appointment-detail'),
    
    # Medical Record URLs
    path('medical-records/', MedicalRecordListCreateView.as_view(), name='medical-record-list'),
    path('medical-records/<int:pk>/', MedicalRecordDetailView.as_view(), name='medical-record-detail'),
]