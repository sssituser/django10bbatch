from django.urls import path
from myapp import views

urlpatterns=[
    path('',views.GetCustomers.as_view(),name='cust_list'),
    path('create/',views.CreateCustomer.as_view()),
    path('edit/<int:pk>/',views.UpdateCustomer.as_view()),
    path('delete/<int:pk>/',views.DeleteCustomer.as_view()),
    path('detail/<int:pk>/',views.GetCustomer.as_view()),
]