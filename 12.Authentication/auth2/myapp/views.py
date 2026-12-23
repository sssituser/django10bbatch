from django.shortcuts import render,redirect
from myapp.forms import RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
# Create your views here.

def home(request):
    return render(request,'myapp/home.html')
@login_required
def uiexam(request):
    return render(request,'myapp/uiex.html')

@login_required
def pythonexam(request):
    return render(request,'myapp/pythonex.html')

@login_required
def javaexam(request):
    return render(request,'myapp/javaex.html')

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        user =  form.save()
        user.set_password(user.password)
        user.save()
        return redirect('login')
    return render(request,'myapp/register.html',{'form':form})

def logoutview(request):
    logout(request)
    return redirect('/')
   