from django.contrib import admin
from .models import MedicalRecord


# @admin.register(MedicalRecord)
# class MedicalRecordAdmin(admin.ModelAdmin):
#     list_display = (
#         'id',
#         'patient',
#         'doctor',
#         'created_at',
#     )

#     list_filter = (
#         'created_at',
#     )

#     search_fields = (
#         'patient__first_name',
#         'doctor__first_name',
#     )