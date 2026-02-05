from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    مدل کاربر سفارشی
    از AbstractUser ارث‌بری می‌کند و فیلدهای اضافی دارد
    """
    email = models.EmailField(
        verbose_name='ایمیل',
        unique=True,
        help_text='آدرس ایمیل کاربر (باید یکتا باشد)'
    )
    
    phone_number = models.CharField(
        verbose_name='شماره تماس',
        max_length=15,
        blank=True,
        null=True,
        help_text='شماره تماس کاربر (اختیاری)'
    )
    
    profile_image = models.ImageField(
        verbose_name='تصویر پروفایل',
        upload_to='profiles/',
        blank=True,
        null=True,
        help_text='تصویر پروفایل کاربر'
    )
    
    created_at = models.DateTimeField(
        verbose_name='تاریخ ثبت‌نام',
        auto_now_add=True
    )
    
    updated_at = models.DateTimeField(
        verbose_name='تاریخ بروزرسانی',
        auto_now=True
    )
    
    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_full_name() or self.email})"
