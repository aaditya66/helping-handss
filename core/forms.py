
from django import forms
from django.contrib.auth.models import User
from .models import ServiceBooking, Caretaker

class HireForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    class Meta:
        model = ServiceBooking
        fields = ['fname','email','address','date','services']

class ApplyForm(forms.ModelForm):
    DOB = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    class Meta:
        model = Caretaker
        fields = ['fname','lname','email','address','DOB','mobile','gender','state','work']

class RegisterUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','email','password']
