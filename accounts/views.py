from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from django.contrib import messages

# ===============================
# API Views (برای موبایل - JSON)
# ===============================

@api_view(['POST'])
@permission_classes([AllowAny])
@authentication_classes([])
@csrf_exempt
def login_view(request):
    """
    API endpoint برای لاگین کاربر

    Body:
        - username: نام کاربری
        - password: رمز عبور

    Returns:
        - token: توکن احراز هویت
        - user_id: شناسه کاربر
        - username: نام کاربری
    """
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({
            'error': 'نام کاربری و رمز عبور الزامی است'
        }, status=400)

    user = authenticate(username=username, password=password)

    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
            'email': user.email
        })

    return Response({
        'error': 'نام کاربری یا رمز عبور اشتباه است'
    }, status=400)

@api_view(['POST'])
def logout_view(request):
    """
    API endpoint برای خروج کاربر

    Headers:
        - Authorization: Token <token>

    Returns:
        - message: پیام موفقیت
    """
    if hasattr(request.user, 'auth_token'):
        request.user.auth_token.delete()
        return Response({
            'message': 'خروج با موفقیت انجام شد'
        })

    return Response({
        'error': 'کاربر لاگین نکرده است'
    }, status=400)


# ===============================
# Template Views (برای وب - HTML)
# ===============================

def login_view_template(request):
    """View برای صفحه لاگین (Template-based)"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'خوش آمدید {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است')
    
    return render(request, 'accounts/login.html')

def logout_view_template(request):
    """View برای خروج (Template-based)"""
    logout(request)
    messages.success(request, 'با موفقیت خارج شدید')
    return redirect('login')
