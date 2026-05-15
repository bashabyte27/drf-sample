from django.db import models

# Create your models here.

class Employee(models.Model):
    emp_id = models.CharField(max_length=10)
    name = models.CharField(max_length=20)
    salary = models.CharField(max_length=10)

