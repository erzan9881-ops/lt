from rest_framework import serializers
from .models import *

class RoomItemSerializer(serializers.ModelSerializer):
    class Meta: model = RoomItem; fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    class Meta: model = Room; fields = '__all__'

class ApartmentSerializer(serializers.ModelSerializer):
    items = RoomItemSerializer(many=True, read_only=True)
    class Meta: model = Apartment; fields = '__all__'

class ResidentSerializer(serializers.ModelSerializer):
    class Meta: model = Resident; fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    class Meta: model = Booking; fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):
    class Meta: model = Service; fields = '__all__'

class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model = Payment; fields = '__all__'