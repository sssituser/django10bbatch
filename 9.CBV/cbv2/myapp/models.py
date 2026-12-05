from django.db import models
from django.urls import reverse
# Create your models here.
class Customer(models.Model):
    CustomerId = models.IntegerField(primary_key=True)
    CustomerName = models.CharField(max_length=40)
    CustomerContact = models.CharField(max_length=10)
    
    def get_absolute_url(self):
       return reverse('cust_list') 

