from django.shortcuts import render
from .models import Customer

# Create your views here.
def customers(request):
    customers = Customer.objects.all()
    return render(request, 'customer/customers.html', {'customers': customers})

def create_customer(request):
    return render(request, 'customer/customer_form.html')
