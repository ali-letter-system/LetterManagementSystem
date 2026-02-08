from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import LetterViewSet
from . import template_views

# =======================
# API Router
# =======================
router = DefaultRouter()
router.register(r'', LetterViewSet, basename='letter')

urlpatterns = [
    # -------- API URLs --------
    path('', include(router.urls)),

    # -------- Template URLs --------
    path('dashboard/', template_views.dashboard_view, name='dashboard'),
    path('compose/', template_views.compose_letter, name='compose_letter'),

    path('letter/<int:pk>/', template_views.letter_detail, name='letter_detail'),
    path('letter/<int:pk>/edit/', template_views.letter_edit, name='letter_edit'),
    path('letter/<int:pk>/send/', template_views.letter_send, name='letter_send'),

    path('letter/<int:letter_id>/archive/', template_views.archive_letter, name='archive_letter'),
    path('archived/', template_views.archived_letters, name='archived_letters'),
]
