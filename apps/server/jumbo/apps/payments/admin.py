from django.contrib import admin
from jumbo.apps.payments.models import CheckoutSession


@admin.register(CheckoutSession)
class PaymentsAdmin(admin.ModelAdmin):
    pass
