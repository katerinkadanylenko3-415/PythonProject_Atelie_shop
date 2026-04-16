from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class ExtendedRegistrationForm(UserCreationForm):

    is_designer = forms.BooleanField(
        required=False,
        label="Я хочу бути дизайнером",
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'is_designer',)


