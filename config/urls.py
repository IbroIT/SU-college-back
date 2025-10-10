

from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter

# import the viewset from the users app
from users.views import PhotoViewSet
from django.views.static import serve
from django.urls import re_path

router = DefaultRouter()
router.register(r'photos', PhotoViewSet, basename='photo')

urlpatterns = [
    path('', include(router.urls)),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Also expose the existing config/pictures/ folder for quick frontend access during development
    # e.g. http://127.0.0.1:8000/pictures/images.png
    pictures_root = settings.BASE_DIR / 'config' / 'pictures'
    urlpatterns += [
        re_path(r'^pictures/(?P<path>.*)$', serve, {'document_root': str(pictures_root)}),
    ]







