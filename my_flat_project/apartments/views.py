from django.shortcuts import render
from rest_framework import viewsets
from .models import Apartment, Resident, Booking, Service, Payment, Room
from .serializers import (
    ApartmentSerializer, ResidentSerializer, BookingSerializer,
    ServiceSerializer, PaymentSerializer, RoomSerializer
)

# --- API ViewSets (Swagger жана API үчүн) ---

class ApartmentViewSet(viewsets.ModelViewSet):
    queryset = Apartment.objects.all()
    serializer_class = ApartmentSerializer

class ResidentViewSet(viewsets.ModelViewSet):
    queryset = Resident.objects.all()
    serializer_class = ResidentSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

# --- HTML View (Шаблонду көрсөтүү үчүн) ---

def apartment_list_view(request):
    apartments = Apartment.objects.all()
    return render(request, 'apartments/list.html', {'apartments': apartments})