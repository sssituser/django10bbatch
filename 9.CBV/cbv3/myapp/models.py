from django.db import models
from django.urls import reverse
# Create your models here.
class Product(models.Model):
    ProductId = models.IntegerField(primary_key=True)
    ProductName = models.CharField(max_length=40)
    ProductImg = models.CharField(max_length=200)
    def get_absolute_url(self):
        return reverse('list')