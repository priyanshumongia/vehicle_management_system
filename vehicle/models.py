# from turtle import mode
from pickle import TRUE
from django.db import models

# Create your models here.

class Vehicle(models.Model):
    vehicle_owner= models.CharField(max_length=50)
    vehicle_name= models.CharField(max_length=50)
    manufacturer = models.CharField(max_length=50)

    model=models.CharField( max_length=50)
    registration_number = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=50)

    image =  models.ImageField( upload_to='vehicle_images/')

    document = models.FileField(upload_to='vehicle_documents/')
    
    
    
    def __str__(self):
        return f"{self.vehicle_name} - {self.registration_number}"
    




class CustomUser(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        # ('user', 'User'),
        ('manager', 'Manager'),
        ('worker', 'Worker'),
    )
    username= models.CharField(max_length=50)
    first_name= models.CharField(max_length=50)
    last_name= models.CharField(max_length=50)
    email= models.EmailField(max_length=20,unique=TRUE)
    password = models.CharField(max_length=255)
    role= models.CharField( max_length=50,choices=ROLE_CHOICES)


    def __str__(self):
        return self.username



