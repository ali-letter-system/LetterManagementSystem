from django.urls import path
from . import template_views

urlpatterns = [
    path('', template_views.dashboard_view, name='dashboard'),
    path('dashboard/', template_views.dashboard_view, name='dashboard'),
    path('compose/', template_views.compose_letter, name='compose'),
    path('letter/<int:pk>/', template_views.letter_detail, name='letter_detail'),
    path('archive/<int:letter_id>/', template_views.archive_letter, name='archive_letter'),
    path('archived/', template_views.archived_letters, name='archived_letters'),
]
