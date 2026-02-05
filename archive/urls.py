from django.urls import path
from .views import (
    ArchivedLetterListView,
    ArchiveLetterView,
    ArchivedLetterDetailView,
)

app_name = 'archive'

urlpatterns = [
    path('', ArchivedLetterListView.as_view(), name='archive-list'),
    path('create/', ArchiveLetterView.as_view(), name='archive-create'),
    path('<int:pk>/', ArchivedLetterDetailView.as_view(), name='archive-detail'),
]
