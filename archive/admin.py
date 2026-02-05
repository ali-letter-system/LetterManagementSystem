from django.contrib import admin
from .models import ArchivedLetter

@admin.register(ArchivedLetter)
class ArchivedLetterAdmin(admin.ModelAdmin):
    list_display = ['letter', 'archived_by', 'archived_at']
    list_filter = ['archived_at']
    search_fields = ['letter__subject', 'archived_by__username']
    date_hierarchy = 'archived_at'
    readonly_fields = ['archived_at']
