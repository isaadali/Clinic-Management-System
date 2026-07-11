from django.contrib import admin
from.models import Patient
# Register your models here.

@admin.register(Patient)
class Patientadmin(admin.ModelAdmin):
    list_display = (
        'id',
        'first_name',
        'last_name',
        'age',
        'gender',
        'phone',
        'created_at',
    )

    search_fields = (
        'first_name',
        'last_name',
        'phone',
    )

    list_filter = (
        'gender',
        'created_at',
    )

    ordering = (
        'last_name',
        'first_name',
    )