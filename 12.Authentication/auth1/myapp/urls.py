from django.urls import path,include
from myapp import views

urlpatterns=[
    path('',views.home),
    path('uiex/',views.uiex),
    path('javaex/',views.javaex),
    path('pythonex/',views.pythonex),
    path('register/',views.register),
    path('logout/',views.logout_view),
    path('accounts/',include('django.contrib.auth.urls'),name='login'),
]