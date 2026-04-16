from django import forms
from .models import Order

from django import forms
from .models import Order, Service

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['service', 'customer_name', 'customer_phone', 'message', 'image']

        widgets = {
            'service': forms.Select(attrs={'class': 'form-select'}),
            'customer_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Ваше ім'я"}),
            'customer_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380...'}),
            'message': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Опишіть, що потрібно зробити'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }


from django import forms
from .models import DesignerProfile, Post

class DesignerProfileForm(forms.ModelForm):
    class Meta:
        model = DesignerProfile
        # Виключаємо 'user', бо ми прив'яжемо його автоматично у views
        fields = ['channel_name', 'full_name', 'phone', 'email', 'specialization', 'about']
        widgets = {
            'channel_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Наприклад: Vintage Style'}),
            'nickname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Твій унікальний псевдонім'}),
            'specialization': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'about': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Опишіть вашу роботу...'}),
        }