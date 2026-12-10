from django.shortcuts import render
from django.urls import reverse_lazy
from myapp.models import Product
from django.views.generic import *
# Create your views here.
class RegisterProuct(CreateView):
    model = Product
    fields= '__all__'

class EditProuct(UpdateView):
    model = Product
    fields= '__all__'

class GetProducts(ListView):
    model = Product
    fields = '__all__'
    context_object_name = 'products'

class GetProduct(DetailView):
    model = Product
    fields = '__all__'
    context_object_name = 'prod'

class RemoveProduct(DeleteView):
    model = Product
    fields ='__all__'
    context_object_name='prod'
    success_url = reverse_lazy('list')
