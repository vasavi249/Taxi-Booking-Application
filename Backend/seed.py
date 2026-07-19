import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taxi_booking.settings')
django.setup()

from taxi_booking.models import Customer, Driver, Vehicle

def seed_data():
    print("Seeding data...")
    # Customers
    c1 = Customer.objects.create(full_name="Alice Smith", email="alice@test.com", phone="1234567890", address="123 Main St", password="pass")
    c2 = Customer.objects.create(full_name="Bob Jones", email="bob@test.com", phone="0987654321", address="456 Elm St", password="pass")
    
    # Drivers
    d1 = Driver.objects.create(driver_name="Charlie Brown", email="charlie@test.com", phone="111222333", license_number="LIC001", experience=5, availability="Available")
    d2 = Driver.objects.create(driver_name="David Lee", email="david@test.com", phone="444555666", license_number="LIC002", experience=3, availability="Busy")
    
    # Vehicles
    Vehicle.objects.create(driver_name=d1, vehicle_type="SUV", vehicle_number="XYZ-1234", seating_capacity=6, model="Toyota Fortuner")
    Vehicle.objects.create(driver_name=d2, vehicle_type="Sedan", vehicle_number="ABC-5678", seating_capacity=4, model="Honda City")
    
    print("Data seeded successfully!")

if __name__ == '__main__':
    seed_data()
