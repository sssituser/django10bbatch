from django.shortcuts import render
from myapp.models import Employee
from django.views.generic import *
# Create your views here.

class RegisterEmployee(CreateView):
    model = Employee
    fields ='__all__'

class GetEmployees(ListView):
    model = Employee
    fields='__all__'

class ModifyEmployee(UpdateView):
    model = Employee
    fields = '__all__'

class GetEmployee(DetailView):
    model = Employee
    fields = '__all__'

from django.urls import reverse_lazy
class DeleteEmployee(DeleteView):
    model = Employee
    success_url = reverse_lazy('list')
