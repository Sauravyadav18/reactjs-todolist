from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.views import View
from .models import Patient, Doctor, Appointment, Invoice


class PatientList(View):
    def get(self, request):
        patients = Patient.objects.all().order_by('last_name', 'first_name')
        return render(request, 'core/patient_list.html', {'patients': patients})


class PatientCreate(View):
    def get(self, request):
        return render(request, 'core/patient_form.html')

    def post(self, request):
        data = request.POST
        Patient.objects.create(
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            date_of_birth=data.get('date_of_birth'),
            gender=data.get('gender', 'other'),
            phone=data.get('phone', ''),
            email=data.get('email', ''),
            address=data.get('address', ''),
            emergency_contact_name=data.get('emergency_contact_name', ''),
            emergency_contact_phone=data.get('emergency_contact_phone', ''),
        )
        return redirect(reverse('patient_list'))


class PatientEdit(View):
    def get(self, request, pk):
        patient = get_object_or_404(Patient, pk=pk)
        return render(request, 'core/patient_form.html', {'patient': patient})

    def post(self, request, pk):
        patient = get_object_or_404(Patient, pk=pk)
        data = request.POST
        for field in ['first_name','last_name','date_of_birth','gender','phone','email','address','emergency_contact_name','emergency_contact_phone']:
            setattr(patient, field, data.get(field, getattr(patient, field)))
        patient.save()
        return redirect(reverse('patient_list'))


class DoctorList(View):
    def get(self, request):
        doctors = Doctor.objects.all().order_by('last_name', 'first_name')
        return render(request, 'core/doctor_list.html', {'doctors': doctors})


class DoctorCreate(View):
    def get(self, request):
        return render(request, 'core/doctor_form.html')

    def post(self, request):
        data = request.POST
        Doctor.objects.create(
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            specialty=data.get('specialty', ''),
            phone=data.get('phone', ''),
            email=data.get('email', ''),
        )
        return redirect(reverse('doctor_list'))


class DoctorEdit(View):
    def get(self, request, pk):
        doctor = get_object_or_404(Doctor, pk=pk)
        return render(request, 'core/doctor_form.html', {'doctor': doctor})

    def post(self, request, pk):
        doctor = get_object_or_404(Doctor, pk=pk)
        data = request.POST
        for field in ['first_name','last_name','specialty','phone','email']:
            setattr(doctor, field, data.get(field, getattr(doctor, field)))
        doctor.save()
        return redirect(reverse('doctor_list'))


class AppointmentList(View):
    def get(self, request):
        appointments = Appointment.objects.select_related('patient', 'doctor').all().order_by('-start_time')
        patients = Patient.objects.all().order_by('last_name')
        doctors = Doctor.objects.all().order_by('last_name')
        return render(request, 'core/appointment_list.html', {
            'appointments': appointments,
            'patients': patients,
            'doctors': doctors,
        })


class AppointmentCreate(View):
    def post(self, request):
        data = request.POST
        Appointment.objects.create(
            patient_id=data.get('patient'),
            doctor_id=data.get('doctor'),
            start_time=data.get('start_time'),
            end_time=data.get('end_time'),
            reason=data.get('reason', ''),
            status='scheduled',
        )
        return redirect(reverse('appointment_list'))


class InvoiceList(View):
    def get(self, request):
        invoices = Invoice.objects.select_related('patient').all().order_by('-invoice_date')
        patients = Patient.objects.all().order_by('last_name')
        return render(request, 'core/invoice_list.html', {'invoices': invoices, 'patients': patients})
