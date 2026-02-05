from django.contrib import admin
from .models import Letter

@admin.register(Letter)
class LetterAdmin(admin.ModelAdmin):
    list_display = ['subject', 'sender', 'receiver', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['subject', 'sender__username', 'receiver__username']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('اطلاعات نامه', {
            'fields': ('sender', 'receiver', 'subject', 'body', 'attachment')
        }),
        ('وضعیت', {
            'fields': ('status',)
        }),
    )
