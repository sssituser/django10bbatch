from myapp import views
from django.urls import path,include

urlpatterns=[
    path('',views.home),
    path('uiexam/',views.uiexam),
    path('pythonexam/',views.pythonexam),
    path('javaexam/',views.javaexam),
    path('register/',views.register),
    path('logout/',views.logoutview),
    path('accounts/',include('django.contrib.auth.urls'),name='login'),
]