from django.contrib import admin
from django.urls import path, include
from django.conf import settings  # Добавьте этот импорт
from django.conf.urls.static import static  # Добавьте этот импорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),  # Подключаем API
]

# Добавляем обработку медиа-файлов только в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)