from django.urls import path, include
from rest_framework import routers
from .views import (
    PatientViewSet,
    DoctorViewSet,
    AppointmentViewSet,
    AdmissionViewSet,
    InvoiceViewSet,
    InvoiceItemViewSet,
    dashboard,
)
from .views_html import (
    PatientList, PatientCreate, PatientEdit,
    DoctorList, DoctorCreate, DoctorEdit,
    AppointmentList, AppointmentCreate,
    InvoiceList,
)


router = routers.DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'admissions', AdmissionViewSet)
router.register(r'invoices', InvoiceViewSet)
router.register(r'invoice-items', InvoiceItemViewSet)


urlpatterns = [
    path('', dashboard, name='dashboard'),
    # UI routes
    path('patients/', PatientList.as_view(), name='patient_list'),
    path('patients/new/', PatientCreate.as_view(), name='patient_create'),
    path('patients/<int:pk>/edit/', PatientEdit.as_view(), name='patient_edit'),

    path('doctors/', DoctorList.as_view(), name='doctor_list'),
    path('doctors/new/', DoctorCreate.as_view(), name='doctor_create'),
    path('doctors/<int:pk>/edit/', DoctorEdit.as_view(), name='doctor_edit'),

    path('appointments/', AppointmentList.as_view(), name='appointment_list'),
    path('appointments/new/', AppointmentCreate.as_view(), name='appointment_create'),

    path('invoices/', InvoiceList.as_view(), name='invoice_list'),
    path('', include(router.urls)),
]
