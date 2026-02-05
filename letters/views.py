from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Letter
from .serializers import LetterSerializer


# ==================== API ViewSets ====================

class LetterViewSet(viewsets.ModelViewSet):
    """
    ViewSet برای مدیریت نامه‌ها (API)
    """
    serializer_class = LetterSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """فقط نامه‌های مربوط به کاربر جاری"""
        user = self.request.user
        
        # اگر کاربر مدیر است، همه نامه‌ها را ببیند
        if user.is_staff or user.is_superuser:
            return Letter.objects.all()
        
        # در غیر این صورت فقط نامه‌های خودش
        return Letter.objects.filter(sender=user) | Letter.objects.filter(receiver=user)

    def perform_create(self, serializer):
        """ذخیره نامه با فرستنده فعلی"""
        serializer.save(sender=self.request.user)

    @action(detail=False, methods=['get'])
    def sent(self, request):
        """نامه‌های ارسال شده توسط کاربر"""
        letters = Letter.objects.filter(sender=request.user)
        serializer = self.get_serializer(letters, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def received(self, request):
        """نامه‌های دریافتی کاربر"""
        letters = Letter.objects.filter(receiver=request.user)
        serializer = self.get_serializer(letters, many=True)
        return Response(serializer.data)


# ==================== Template Views ====================

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Letter

@login_required
def dashboard_view(request):
    user = request.user

    # نامه‌های دریافتی
    inbox_letters = Letter.objects.filter(
        receiver=user,
        status__in=['sent', 'edited']
    ).order_by('-created_at')

    # نامه‌های ارسالی
    sent_letters = Letter.objects.filter(
        sender=user,
        status__in=['sent', 'edited']
    ).order_by('-created_at')

    # پیش‌نویس‌ها
    draft_letters = Letter.objects.filter(
        sender=user,
        status='draft'
    ).order_by('-created_at')

    context = {
        'inbox_letters': inbox_letters,
        'sent_letters': sent_letters,
        'draft_letters': draft_letters,
    }

    return render(request, 'letters/dashboard.html', context)



@login_required
def compose_view(request):
    """
    صفحه نوشتن نامه جدید
    """
    if request.method == 'POST':
        subject = request.POST.get('subject')
        content = request.POST.get('content')
        receiver_username = request.POST.get('receiver')
        
        # Validation
        if not all([subject, content, receiver_username]):
            messages.error(request, 'لطفاً تمام فیلدها را پر کنید')
            return render(request, 'letters/compose.html')
        
        # پیدا کردن گیرنده
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            receiver = User.objects.get(username=receiver_username)
        except User.DoesNotExist:
            messages.error(request, 'کاربر گیرنده یافت نشد')
            return render(request, 'letters/compose.html')
        
        # ایجاد نامه
        letter = Letter.objects.create(
            sender=request.user,
            receiver=receiver,
            subject=subject,
            content=content
        )
        
        messages.success(request, 'نامه با موفقیت ارسال شد')
        return redirect('letter_detail', pk=letter.pk)
    
    return render(request, 'letters/compose.html')


@login_required
def letter_list_view(request):
    """
    صفحه لیست نامه‌ها
    """
    user = request.user
    
    # فیلتر بر اساس نوع
    filter_type = request.GET.get('filter', 'all')
    
    if filter_type == 'sent':
        letters = Letter.objects.filter(sender=user)
    elif filter_type == 'received':
        letters = Letter.objects.filter(receiver=user)
    else:
        letters = (
            Letter.objects.filter(sender=user) | 
            Letter.objects.filter(receiver=user)
        ).distinct()
    
    letters = letters.order_by('-created_at')
    
    context = {
        'letters': letters,
        'filter_type': filter_type,
    }
    
    return render(request, 'letters/letter_list.html', context)


@login_required
def letter_detail_view(request, pk):
    """
    صفحه جزئیات نامه
    """
    letter = get_object_or_404(Letter, pk=pk)
    
    # بررسی دسترسی
    if letter.sender != request.user and letter.receiver != request.user:
        if not (request.user.is_staff or request.user.is_superuser):
            messages.error(request, 'شما اجازه دسترسی به این نامه را ندارید')
            return redirect('dashboard')
    
    # علامت‌گذاری به عنوان خوانده شده
    if letter.receiver == request.user and not letter.is_read:
        letter.is_read = True
        letter.save()
    
    context = {
        'letter': letter,
    }
    
    return render(request, 'letters/letter_detail.html', context)
