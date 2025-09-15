from decimal import Decimal
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import InvoiceItem


def _recompute_invoice_total(invoice):
    total = Decimal('0.00')
    for item in invoice.items.all():
        total += item.line_total
    invoice.total_amount = total
    invoice.save(update_fields=['total_amount'])


@receiver(post_save, sender=InvoiceItem)
def update_invoice_total_on_save(sender, instance, **kwargs):
    _recompute_invoice_total(instance.invoice)


@receiver(post_delete, sender=InvoiceItem)
def update_invoice_total_on_delete(sender, instance, **kwargs):
    _recompute_invoice_total(instance.invoice)
