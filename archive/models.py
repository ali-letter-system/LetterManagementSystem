from django.db import models
from django.conf import settings
from letters.models import Letter


class ArchivedLetter(models.Model):
    """مدل بایگانی نامه‌ها"""
    letter = models.ForeignKey(
        Letter,
        on_delete=models.CASCADE,
        related_name='archives',
        verbose_name='نامه'
    )
    archived_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='archived_letters',
        verbose_name='کاربر بایگانی‌کننده'
    )
    archived_at = models.DateTimeField(
        verbose_name='تاریخ بایگانی',
        auto_now_add=True
    )

    class Meta:
        verbose_name = 'نامه بایگانی‌شده'
        verbose_name_plural = 'نامه‌های بایگانی‌شده'
        ordering = ['-archived_at']

    def __str__(self):
        return f"نامه بایگانی‌شده: {self.letter.subject}"
