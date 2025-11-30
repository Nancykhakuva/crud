from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    contact_email = models.EmailField(max_length=254)
    hire_date = models.DateField(max_length=80)

    def __str__(self):
        return self.name
