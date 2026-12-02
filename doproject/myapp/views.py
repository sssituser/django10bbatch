from django.shortcuts import render,redirect
from myapp.models import Customer
from myapp.forms import CustomerForm
# Create your views here.
def home(request):
    customers = Customer.objects.all()
    return render(request,'myapp/home.html',{'customers':customers})

def register(request):
    form =CustomerForm()
    if request.method=="POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return redirect('/')
    return render(request,'myapp/register.html',{'form':form})
