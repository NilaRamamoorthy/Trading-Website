from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    mobile_no = forms.CharField(max_length=15, required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'input-custom'}),
            'mobile_no': forms.TextInput(attrs={'class': 'input-custom'}),
            'email': forms.EmailInput(attrs={'class': 'input-custom'}),
            'password1': forms.PasswordInput(attrs={'class': 'input-custom'}),
            'password2': forms.PasswordInput(attrs={'class': 'input-custom'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="E-mail Id")
