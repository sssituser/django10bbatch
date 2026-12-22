from django.shortcuts import render
from rest_framework import viewsets
from myapp.models import Employee
from myapp.serializers import EmployeeSerialier
# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerialier
