import re
from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone_number', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu nome'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu email'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu telefone'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu endereço'}),
        }

    def clean_name(self):
        return self.cleaned_data['name'].strip().title()

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()

    def clean_phone_number(self):
        return re.sub(r'\D', '', self.cleaned_data['phone_number'])

    def clean_address(self):
        return self.cleaned_data['address'].strip().title()
