from django.db import models
import uuid

class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.full_name

class Driver(models.Model):
    AVAILABILITY_CHOICES = [
        ('Available', 'Available'),
        ('Busy', 'Busy'),
        ('Offline', 'Offline'),
    ]
    driver_id = models.AutoField(primary_key=True)
    driver_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    license_number = models.CharField(max_length=50, unique=True)
    experience = models.IntegerField(help_text="Years of experience")
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='Offline')

    def __str__(self):
        return self.driver_name

class Vehicle(models.Model):
    VEHICLE_TYPES = [
        ('Sedan', 'Sedan'),
        ('SUV', 'SUV'),
        ('Luxury', 'Luxury'),
        ('Bike', 'Bike'),
        ('Auto', 'Auto'),
        ('Hatchback', 'Hatchback'),
    ]
    vehicle_id = models.AutoField(primary_key=True)
    driver_name = models.OneToOneField(Driver, on_delete=models.CASCADE, related_name='vehicle')
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    vehicle_number = models.CharField(max_length=20, unique=True)
    seating_capacity = models.IntegerField()
    model = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.vehicle_number} ({self.vehicle_type})"

class Booking(models.Model):
    RIDE_STATUS_CHOICES = [
        ('Requested', 'Requested'),
        ('Accepted', 'Accepted'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    booking_id = models.AutoField(primary_key=True)
    customer_name = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='bookings')
    driver_name = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    pickup_location = models.CharField(max_length=255)
    drop_location = models.CharField(max_length=255)
    booking_date = models.DateTimeField(auto_now_add=True)
    fare = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    ride_status = models.CharField(max_length=20, choices=RIDE_STATUS_CHOICES, default='Requested')

    def __str__(self):
        return f"Booking {self.booking_id} - {self.customer_name}"

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('UPI', 'UPI'),
        ('Debit Card', 'Debit Card'),
        ('Credit Card', 'Credit Card'),
        ('Wallet', 'Wallet'),
        ('Cash', 'Cash'),
    ]
    PAYMENT_STATUS_CHOICES = [
        ('Success', 'Success'),
        ('Pending', 'Pending'),
        ('Failed', 'Failed'),
    ]
    payment_id = models.AutoField(primary_key=True)
    booking_id = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='payment')
    customer_name = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='Pending')
    transaction_id = models.CharField(max_length=100, unique=True, default=uuid.uuid4)
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment {self.payment_id} - {self.payment_status}"
