from django.urls import path
from .template_views import (
    archived_letters_view,
    archive_letter_action,
    unarchive_letter_action
)

app_name = 'archive_template'

urlpatterns = [
    path('archived/', archived_letters_view, name='archived_letters'),
    path('archive/<int:letter_id>/', archive_letter_action, name='archive_letter'),
    path('unarchive/<int:archive_id>/', unarchive_letter_action, name='unarchive_letter'),
]
