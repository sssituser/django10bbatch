from django.urls import path
from myapp import views

urlpatterns=[
    path('',views.home),
    path('register/',views.register),
    path('about/',views.about),
    path('contact/',views.contact),
    path('edit/<int:id>/',views.edit),
    path('details/<int:id>/',views.details),
    path('delete/<int:id>/',views.delete),
    path('employees/',views.employees),
]