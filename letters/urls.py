from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LetterViewSet

# ایجاد Router برای ViewSet
router = DefaultRouter()
router.register(r'', LetterViewSet, basename='letter')

urlpatterns = [
    path('', include(router.urls)),
]
