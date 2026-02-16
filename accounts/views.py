from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin
from accounts.forms import CustomUserCreationForm

# Create your views here.
class SignUpView(generic.CreateView):
    form_class=UserCreationForm
    success_url=reverse_lazy('login')
    template_name='registration/signup.html'
#class ProfileView(LoginRequiredMixin, generic.TemplateView):#au lieu d'utiliser token on use loginrequiredMixin
 #   template_name = 'profile.html'

class ProfileView(PermissionRequiredMixin, LoginRequiredMixin, generic.TemplateView):#au lieu d'utiliser token on use loginrequiredMixin
    template_name = 'profile.html'
    permission_required='auth.view_user'