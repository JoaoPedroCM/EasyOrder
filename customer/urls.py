'''My URL Configuration'''
from django.urls import path
from . import views

urlpatterns = [
    path('', views.customers, name='customers'),
    path('create/', views.create_customer, name='customer_create'),
    path('edit/<int:customer_id>/', views.edit_customer, name='edit_customer'),
]
