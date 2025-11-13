from django import forms
from .models import Order


class OrderCreateForm(forms.ModelForm):
    """Order creation form"""
    
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'phone', 
                 'address', 'city', 'postal_code', 'country']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Adınız'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Soyadınız'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'E-posta adresiniz'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Telefon numaranız'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tam adresiniz',
                'rows': 3
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Şehir'
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Posta kodu'
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'value': 'Türkiye'
            }),
        }
