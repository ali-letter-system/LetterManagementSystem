# LetterManagementSystem/accounts/template_urls.py
from django.urls import path
from . import template_views

# 🔴 اصلاح شد: تعریف Namespace برای استفاده در Reverse Matching
app_name = 'accounts_templates'

urlpatterns = [
    path('login/', template_views.login_view, name='login'),
    path('logout/', template_views.logout_view, name='logout'),
]
