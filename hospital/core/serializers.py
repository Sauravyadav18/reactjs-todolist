from decimal import Decimal
from rest_framework import serializers
from .models import Patient, Doctor, Appointment, Admission, Invoice, InvoiceItem


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    patient_detail = PatientSerializer(source='patient', read_only=True)
    doctor_detail = DoctorSerializer(source='doctor', read_only=True)

    class Meta:
        model = Appointment
        fields = '__all__'


class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = '__all__'
        read_only_fields = ('line_total',)


class AdmissionSerializer(serializers.ModelSerializer):
    patient_detail = PatientSerializer(source='patient', read_only=True)
    attending_doctor_detail = DoctorSerializer(source='attending_doctor', read_only=True)

    class Meta:
        model = Admission
        fields = '__all__'


class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True, required=False)
    patient_detail = PatientSerializer(source='patient', read_only=True)

    class Meta:
        model = Invoice
        fields = '__all__'

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        invoice = super().create(validated_data)
        total = Decimal('0.00')
        for item_data in items_data:
            item = InvoiceItem.objects.create(invoice=invoice, **item_data)
            total += item.line_total
        invoice.total_amount = total
        invoice.save(update_fields=['total_amount'])
        return invoice

    def update(self, instance, validated_data):
        items_data = validated_data.pop('items', None)
        invoice = super().update(instance, validated_data)
        if items_data is not None:
            instance.items.all().delete()
            total = Decimal('0.00')
            for item_data in items_data:
                item = InvoiceItem.objects.create(invoice=invoice, **item_data)
                total += item.line_total
            invoice.total_amount = total
            invoice.save(update_fields=['total_amount'])
        return invoice
