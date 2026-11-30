from django import forms
from .models import Platillo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class PlatilloForm(forms.ModelForm):
    class Meta:
        model = Platillo
        fields = ['nombre', 'apellidos', 'fecha_nac']


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
