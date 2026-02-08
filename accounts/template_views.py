# LetterManagementSystem/accounts/template_views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def login_view(request):
    """صفحه لاگین با Session"""

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'خوش آمدید {user.username}!')

            # redirect به صفحه‌ای که کاربر می‌خواست برود
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')

    return render(request, 'accounts/login.html')

def logout_view(request):
    """خروج کاربر"""
    logout(request)
    messages.info(request, 'شما با موفقیت خارج شدید.')
    # 🔴 اصلاح شد: از Namespace استفاده می‌کند
    return redirect('accounts_templates:login')
