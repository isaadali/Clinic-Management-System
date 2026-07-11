from django.db import models

# Create your models here.
class Medicine(models.Model):
    name=models.CharField(max_length=50)
    total_boxes=models.PositiveIntegerField()
    tablets_per_box=models.PositiveIntegerField()
    box_price=models.PositiveBigIntegerField()

    @property
    def price_per_tablet(self):
        return self.box_price / self.tablets_per_box
    def __str__(self):
        return f"Dr.{self.name}"
    

