from django.db import models
from patients.models import Patient

# Create your models here.
class MedicalRecord(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
   # doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    diagnosis = models.TextField()
    prescription = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    def __str__(self):
        return f"{self.patient}" 