from django.db import models

# Create your models here.
class Patient(models.Model):
    Gender_Choices=[('M','Male'),('F','Female')]
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50)
    age=models.PositiveIntegerField()
    gender=models.CharField(max_length=1,choices=Gender_Choices)
    phone=models.CharField(max_length=15)
    address=models.TextField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    bill=models.PositiveIntegerField()
    def __str__(self):
        return f"{self.first_name} {self.last_name}"