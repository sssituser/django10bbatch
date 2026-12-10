from django.urls import path
from myapp import views

urlpatterns=[
    path('',views.GetProducts.as_view(),name='list'),
    path('create/',views.RegisterProuct.as_view()),
    path('edit/<int:pk>/',views.EditProuct.as_view()),
    path('detail/<int:pk>/',views.GetProduct.as_view()),
    path('delete/<int:pk>/',views.RemoveProduct.as_view()),       
]