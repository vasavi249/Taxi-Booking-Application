from django.contrib import admin
from .models import Customer, Driver, Vehicle, Booking, Payment

admin.site.register(Customer)
admin.site.register(Driver)
admin.site.register(Vehicle)
admin.site.register(Booking)
admin.site.register(Payment)
