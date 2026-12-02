from django.contrib import admin
from myapp.models import Customer
# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
    list_display=["CustomerId","CustomerName","CustomerContact"]
    class Meta:
        model = Customer
        fields ='__all__'
admin.site.register(Customer,CustomerAdmin)
