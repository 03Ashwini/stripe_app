from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'quantity', 'amount_cents', 'paid', 'created_at')
    readonly_fields = ('created_at',)
