from django.urls import path
from myapp import views
urlpatterns=[
    path('',views.GetEmployees.as_view(),name='list'),
    path('create/',views.RegisterEmployee.as_view()),
    path('edit/<int:pk>/',views.ModifyEmployee.as_view()),
    path('detail/<int:pk>/',views.GetEmployee.as_view()),
    path('delete/<int:pk>/',views.DeleteEmployee.as_view()),
]