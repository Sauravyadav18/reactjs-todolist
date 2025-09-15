from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from core.models import Patient, Doctor, Appointment, Admission, Invoice


class Command(BaseCommand):
    help = 'Seed demo data including a superuser if not exists.'

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin')
            self.stdout.write(self.style.SUCCESS('Created superuser admin/admin'))
        else:
            self.stdout.write('Superuser already exists')

        # Create some demo doctors and patients
        doc, _ = Doctor.objects.get_or_create(first_name='Alice', last_name='House', specialty='Cardiology')
        pat, _ = Patient.objects.get_or_create(first_name='John', last_name='Doe', date_of_birth='1980-01-01', gender='male')

        appt, _ = Appointment.objects.get_or_create(
            patient=pat,
            doctor=doc,
            start_time=timezone.now() + timezone.timedelta(days=1),
            end_time=timezone.now() + timezone.timedelta(days=1, hours=1),
            reason='Checkup',
        )

        _ = Admission.objects.get_or_create(
            patient=pat,
            attending_doctor=doc,
            admitted_at=timezone.now() - timezone.timedelta(days=10),
            discharged_at=timezone.now() - timezone.timedelta(days=7),
            room_number='101A',
            diagnosis='Hypertension',
        )

        _ = Invoice.objects.get_or_create(
            patient=pat,
            appointment=appt,
            invoice_date=timezone.now().date(),
            status='issued',
            total_amount=0,
        )

        self.stdout.write(self.style.SUCCESS('Seeded demo data'))
