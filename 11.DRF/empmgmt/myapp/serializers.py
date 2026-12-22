from myapp.models import Employee
from rest_framework import serializers

class EmployeeSerialier(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields ='__all__'