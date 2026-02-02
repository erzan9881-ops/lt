from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApartmentViewSet, ResidentViewSet, BookingViewSet,
    ServiceViewSet, PaymentViewSet, RoomViewSet, apartment_list_view
)

# Роутер API эндпоинттерин автоматтык түрдө түзөт
router = DefaultRouter()
router.register(r'apartments', ApartmentViewSet)
router.register(r'residents', ResidentViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'rooms', RoomViewSet)

urlpatterns = [
    # API үчүн (Swagger ушул жерди окуйт)
    path('api/', include(router.urls)),

    # HTML Шаблон үчүн (Браузерден көрүү үчүн)
    path('list/', apartment_list_view, name='apartment-list'),
]