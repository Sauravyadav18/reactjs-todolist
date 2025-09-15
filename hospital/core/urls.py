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


router = routers.DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'admissions', AdmissionViewSet)
router.register(r'invoices', InvoiceViewSet)
router.register(r'invoice-items', InvoiceItemViewSet)


urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('', include(router.urls)),
]
