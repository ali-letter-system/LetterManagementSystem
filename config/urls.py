from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ===== Admin =====
    path('admin/', admin.site.urls),

    # ===== API URLs =====
    path('api/accounts/', include('accounts.urls')),
    path('api/letters/', include('letters.urls')),
    path('api/archive/', include('archive.urls')),

    # ===== Template URLs =====
    path('accounts/', include('accounts.template_urls')),
    path('letters/', include('letters.template_urls')),
    path('archive/', include('archive.template_urls')),

    # ===== Home / Dashboard =====
    path('', include('letters.template_urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT
    )
