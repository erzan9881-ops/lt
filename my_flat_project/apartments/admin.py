from django.contrib import admin
from .models import *

admin.site.register(RoomItem)
admin.site.register(Apartment)
admin.site.register(Room)
admin.site.register(Resident)
admin.site.register(Booking)
admin.site.register(Service)
admin.site.register(Payment)