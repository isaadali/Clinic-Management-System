from django.contrib import admin
from .models import Medicine

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = (
        
        'name',
        'total_boxes',
        'tablets_per_box',
        'box_price'
    )
    search_fields = (
        'Name',
    )
