from django.db import models
from django.conf import settings
from django.utils import timezone


class Letter(models.Model):
    """
    مدل مدیریت نامه‌ها در سیستم داخلی
    """
    STATUS_CHOICES = [
        ('draft', 'پیش‌نویس'),
        ('sent', 'ارسال شده'),
        ('read', 'خوانده شده'),
        ('archived', 'بایگانی شده'),
    ]

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_letters',
        verbose_name='فرستنده'
    )
    receiver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='received_letters',
        verbose_name='گیرنده'
    )
    subject = models.CharField(
        max_length=200,
        verbose_name='موضوع'
    )
    body = models.TextField(verbose_name='متن نامه')

    # پیوست (فایل یا تصویر)
    attachment = models.FileField(
        upload_to='attachments/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='پیوست'
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='draft',
        verbose_name='وضعیت'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    sent_at = models.DateTimeField(blank=True, null=True, verbose_name='تاریخ ارسال')
    read_at = models.DateTimeField(blank=True, null=True, verbose_name='تاریخ خوانده شدن')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'نامه'
        verbose_name_plural = 'نامه‌ها'

    def send(self):
        """ارسال نامه و ثبت تاریخ ارسال"""
        self.status = 'sent'
        self.sent_at = timezone.now()
        self.save()

    def mark_as_read(self):
        """تغییر وضعیت به خوانده شده"""
        if not self.read_at:
            self.status = 'read'
            self.read_at = timezone.now()
            self.save()

    def __str__(self):
        return f"{self.subject} | {self.sender} → {self.receiver}"
