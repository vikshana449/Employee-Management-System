from django.db import models

# Create your models here.
class employee(models.Model):
    empname=models.CharField(max_length=100)
    empid=models.IntegerField()
    designation=models.CharField(max_length=100)
    dateofjoining=models.DateField()
    department=models.CharField(max_length=100)
    salarypackage=models.IntegerField()
    experience=models.IntegerField()
class holidays(models.Model):
    date=models.DateField()
    occation=models.TextField()

class news(models.Model):
    occation=models.TextField()
