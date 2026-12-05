from django.shortcuts import render
from myapp.models import Customer
from django.urls import reverse_lazy
from django.views.generic import *
# Create your views here.
class CreateCustomer(CreateView):
    model = Customer
    fields ='__all__'
class UpdateCustomer(UpdateView):
    model = Customer
    fields= '__all__'
class GetCustomers(ListView):
    model = Customer
    fields = '__all__'

class GetCustomer(DetailView):
    model = Customer
    fields = '__all__'
    
class DeleteCustomer(DeleteView):
    model = Customer
    fields = '__all__'
    success_url = reverse_lazy('cust_list')
