# accounts/template_urls.py
from django.urls import path
from . import template_views

urlpatterns = [
    path('login/', template_views.login_view, name='login'),
    path('logout/', template_views.logout_view, name='logout'),
]
