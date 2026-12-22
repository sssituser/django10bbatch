from rest_framework import serializers
from myapp.models import Product

class ProductSerilizer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields ='__all__'