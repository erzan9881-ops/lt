from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apartments.views import apartment_list_view # Импортту текшер!

urlpatterns = [
    # 1. Башкы бет (127.0.0.1:8000) - эми 404 бербейт!
    path('', apartment_list_view, name='home'),

    # 2. Админка (Маалымат кошуу үчүн)
    path('admin/', admin.site.urls),

    # 3. API жана Swagger
    path('api/', include('apartments.urls')),
]

# Сүрөттөр экрандан көрүнүшү үчүн бул блок ШАРТ:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)