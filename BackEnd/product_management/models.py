from django.db import models
from authentication.models import CustomUser

# Create your models here.

class Product(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE) # Can be a Vendor
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    category = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

