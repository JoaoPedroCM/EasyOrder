from django.shortcuts import render, redirect
from .models import Customer

# Create your views here.
def customers(request):
    customers = Customer.objects.all().order_by('name')
    return render(request, 'customer/customers.html', {'customers': customers})

def create_customer(request):
    if request.method == 'POST':
        name = request.POST.get('customer_name')
        email = request.POST.get('customer_email')
        phone = request.POST.get('customer_phone')
        address = request.POST.get('customer_adress')


        Customer.objects.create(
            name=name,
            email=email,
            phone_number=phone,
            address=address,
        )

        return redirect('customers')
    return render(request,'customer/customer_form.html')
