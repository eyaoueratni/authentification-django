from django.contrib.auth.forms import UserCreationForm;
from django.contrib.auth.models import User;
from django import forms;
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model=User
        fields=('email','password1','password2')
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['email'].widget.attrs.update({'class':'from-control','placeholder':'enter your email'})
        self.fields['password1'].widget.attrs.update({'class':'from-control','placeholder':'enter password'})   
        self.fields['password2'].widget.attrs.update({'class':'from-control','placeholder':'confirm password'})