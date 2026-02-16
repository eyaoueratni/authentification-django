from django.contrib import admin
from django.urls import include, path
from django.views.generic.base import TemplateView
from accounts.views import ProfileView, SignUpView

urlpatterns = [
    path('signup/', SignUpView.as_view(),name='signup'),
    path('',TemplateView.as_view(template_name='home.html'),name='home'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('profile/', ProfileView.as_view(), name='profile'),
]
