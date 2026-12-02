from myapp.models  import Customer
from django import forms

class CustomerForm(forms.ModelForm):
    CustomerId = forms.IntegerField()
    CustomerName = forms.CharField(max_length=40)
    CustomerContact = forms.CharField(max_length=10)
    class Meta:
        model = Customer
        fields='__all__'
    