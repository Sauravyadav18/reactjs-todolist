from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render
from django.utils import timezone
from rest_framework import viewsets, permissions, filters
from .models import Patient, Doctor, Appointment, Admission, Invoice, InvoiceItem
from .serializers import (
    PatientSerializer,
    DoctorSerializer,
    AppointmentSerializer,
    AdmissionSerializer,
    InvoiceSerializer,
    InvoiceItemSerializer,
)


class DefaultPermission(permissions.DjangoModelPermissionsOrAnonReadOnly):
    pass


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by('last_name', 'first_name')
    serializer_class = PatientSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['gender']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    ordering_fields = ['first_name', 'last_name', 'created_at']


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by('last_name', 'first_name')
    serializer_class = DoctorSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = []
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'specialty']
    ordering_fields = ['first_name', 'last_name', 'specialty', 'created_at']


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related('patient', 'doctor').all()
    serializer_class = AppointmentSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'doctor', 'patient']
    search_fields = ['reason', 'notes', 'patient__first_name', 'patient__last_name', 'doctor__last_name']
    ordering_fields = ['start_time', 'end_time', 'created_at']


class AdmissionViewSet(viewsets.ModelViewSet):
    queryset = Admission.objects.select_related('patient', 'attending_doctor').all()
    serializer_class = AdmissionSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['attending_doctor', 'patient']
    search_fields = ['diagnosis', 'notes', 'patient__first_name', 'patient__last_name']
    ordering_fields = ['admitted_at', 'discharged_at', 'created_at']


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related('patient').prefetch_related('items').all()
    serializer_class = InvoiceSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'patient']
    search_fields = ['notes', 'patient__first_name', 'patient__last_name']
    ordering_fields = ['invoice_date', 'due_date', 'total_amount', 'created_at']


class InvoiceItemViewSet(viewsets.ModelViewSet):
    queryset = InvoiceItem.objects.select_related('invoice').all()
    serializer_class = InvoiceItemSerializer
    permission_classes = [DefaultPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['invoice']
    search_fields = ['description']
    ordering_fields = ['line_total', 'unit_price', 'quantity']


def dashboard(request):
    context = {
        'counts': {
            'patients': Patient.objects.count(),
            'doctors': Doctor.objects.count(),
            'appointments': Appointment.objects.count(),
            'admissions': Admission.objects.count(),
            'invoices': Invoice.objects.count(),
        },
        'upcoming_appointments': Appointment.objects.select_related('patient', 'doctor')
        .filter(start_time__gte=timezone.now())
        .order_by('start_time')[:10],
    }
    return render(request, 'core/dashboard.html', context)

# Create your views here.
