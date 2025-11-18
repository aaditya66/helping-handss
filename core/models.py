
from django.db import models

class ServiceBooking(models.Model):
    fname = models.CharField(max_length=120)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    date = models.DateField()
    services = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fname} - {self.services} on {self.date}"

class Caretaker(models.Model):
    fname = models.CharField(max_length=120)
    lname = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=255)
    DOB = models.DateField()
    mobile = models.CharField(max_length=20, blank=True)
    gender = models.CharField(max_length=20)
    state = models.CharField(max_length=120)
    work = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fname} {self.lname} ({self.work})"
