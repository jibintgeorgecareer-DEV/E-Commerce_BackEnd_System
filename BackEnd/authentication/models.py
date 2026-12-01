from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    ROLES = (
        ('CUSTOMER','customer'),
        ('VENDOR','vendor'),
        ('ADMIN','admin')
    )

    role = models.CharField(max_length=20, choices=ROLES, default='CUSTOMER')
    phone = models.CharField(max_length=11, blank=True, null=True)

