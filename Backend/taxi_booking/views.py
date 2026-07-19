import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Customer, Driver, Vehicle, Booking, Payment

def create_response(status_code, message, data=None):
    response = {'status': status_code, 'message': message}
    if data is not None:
        response['data'] = data
    return JsonResponse(response, status=status_code)

# ---------------- CUSTOMER APIs ----------------

@csrf_exempt
def get_customers(request):
    if request.method == 'GET':
        customers = list(Customer.objects.values())
        return create_response(200, "Customers fetched successfully", customers)
    return create_response(405, "Method not allowed")

@csrf_exempt
def add_customer(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            customer = Customer.objects.create(
                full_name=data['full_name'],
                email=data['email'],
                phone=data['phone'],
                address=data['address'],
                password=data['password']
            )
            return create_response(201, "Customer created successfully", {"customer_id": customer.customer_id})
        except Exception as e:
            return create_response(400, f"Error creating customer: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def update_customer(request, id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
            customer = Customer.objects.get(pk=id)
            for key, value in data.items():
                setattr(customer, key, value)
            customer.save()
            return create_response(200, "Customer updated successfully")
        except Customer.DoesNotExist:
            return create_response(404, "Customer not found")
        except Exception as e:
            return create_response(400, f"Error updating customer: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def delete_customer(request, id):
    if request.method == 'DELETE':
        try:
            customer = Customer.objects.get(pk=id)
            customer.delete()
            return create_response(200, "Customer deleted successfully")
        except Customer.DoesNotExist:
            return create_response(404, "Customer not found")
    return create_response(405, "Method not allowed")

# ---------------- DRIVER APIs ----------------

@csrf_exempt
def get_drivers(request):
    if request.method == 'GET':
        drivers = list(Driver.objects.values())
        return create_response(200, "Drivers fetched successfully", drivers)
    return create_response(405, "Method not allowed")

@csrf_exempt
def add_driver(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            driver = Driver.objects.create(
                driver_name=data['driver_name'],
                email=data['email'],
                phone=data['phone'],
                license_number=data['license_number'],
                experience=data['experience'],
                availability=data.get('availability', 'Offline')
            )
            return create_response(201, "Driver created successfully", {"driver_id": driver.driver_id})
        except Exception as e:
            return create_response(400, f"Error creating driver: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def update_driver(request, id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
            driver = Driver.objects.get(pk=id)
            for key, value in data.items():
                setattr(driver, key, value)
            driver.save()
            return create_response(200, "Driver updated successfully")
        except Driver.DoesNotExist:
            return create_response(404, "Driver not found")
        except Exception as e:
            return create_response(400, f"Error updating driver: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def delete_driver(request, id):
    if request.method == 'DELETE':
        try:
            driver = Driver.objects.get(pk=id)
            driver.delete()
            return create_response(200, "Driver deleted successfully")
        except Driver.DoesNotExist:
            return create_response(404, "Driver not found")
    return create_response(405, "Method not allowed")

# ---------------- VEHICLE APIs ----------------

@csrf_exempt
def get_vehicles(request):
    if request.method == 'GET':
        vehicles = list(Vehicle.objects.values())
        return create_response(200, "Vehicles fetched successfully", vehicles)
    return create_response(405, "Method not allowed")

@csrf_exempt
def add_vehicle(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            driver = Driver.objects.get(pk=data['driver_id'])
            vehicle = Vehicle.objects.create(
                driver_name=driver,
                vehicle_type=data['vehicle_type'],
                vehicle_number=data['vehicle_number'],
                seating_capacity=data['seating_capacity'],
                model=data['model']
            )
            return create_response(201, "Vehicle created successfully", {"vehicle_id": vehicle.vehicle_id})
        except Driver.DoesNotExist:
            return create_response(404, "Driver not found")
        except Exception as e:
            return create_response(400, f"Error creating vehicle: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def update_vehicle(request, id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
            vehicle = Vehicle.objects.get(pk=id)
            for key, value in data.items():
                if key == 'driver_id':
                    driver = Driver.objects.get(pk=value)
                    vehicle.driver_name = driver
                else:
                    setattr(vehicle, key, value)
            vehicle.save()
            return create_response(200, "Vehicle updated successfully")
        except Vehicle.DoesNotExist:
            return create_response(404, "Vehicle not found")
        except Driver.DoesNotExist:
            return create_response(404, "Driver not found")
        except Exception as e:
            return create_response(400, f"Error updating vehicle: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def delete_vehicle(request, id):
    if request.method == 'DELETE':
        try:
            vehicle = Vehicle.objects.get(pk=id)
            vehicle.delete()
            return create_response(200, "Vehicle deleted successfully")
        except Vehicle.DoesNotExist:
            return create_response(404, "Vehicle not found")
    return create_response(405, "Method not allowed")

# ---------------- BOOKING APIs ----------------

@csrf_exempt
def get_bookings(request):
    if request.method == 'GET':
        bookings = list(Booking.objects.values())
        return create_response(200, "Bookings fetched successfully", bookings)
    return create_response(405, "Method not allowed")

@csrf_exempt
def add_booking(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            customer = Customer.objects.get(pk=data['customer_id'])
            driver = None
            if 'driver_id' in data and data['driver_id']:
                driver = Driver.objects.get(pk=data['driver_id'])
            
            booking = Booking.objects.create(
                customer_name=customer,
                driver_name=driver,
                pickup_location=data['pickup_location'],
                drop_location=data['drop_location'],
                fare=data.get('fare'),
                ride_status=data.get('ride_status', 'Requested')
            )
            return create_response(201, "Booking created successfully", {"booking_id": booking.booking_id})
        except Customer.DoesNotExist:
            return create_response(404, "Customer not found")
        except Driver.DoesNotExist:
            return create_response(404, "Driver not found")
        except Exception as e:
            return create_response(400, f"Error creating booking: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def update_booking(request, id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
            booking = Booking.objects.get(pk=id)
            for key, value in data.items():
                if key == 'customer_id':
                    booking.customer_name = Customer.objects.get(pk=value)
                elif key == 'driver_id':
                    booking.driver_name = Driver.objects.get(pk=value)
                else:
                    setattr(booking, key, value)
            booking.save()
            return create_response(200, "Booking updated successfully")
        except Booking.DoesNotExist:
            return create_response(404, "Booking not found")
        except (Customer.DoesNotExist, Driver.DoesNotExist):
            return create_response(404, "Customer or Driver not found")
        except Exception as e:
            return create_response(400, f"Error updating booking: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def delete_booking(request, id):
    if request.method == 'DELETE':
        try:
            booking = Booking.objects.get(pk=id)
            booking.delete()
            return create_response(200, "Booking deleted successfully")
        except Booking.DoesNotExist:
            return create_response(404, "Booking not found")
    return create_response(405, "Method not allowed")

# ---------------- PAYMENT APIs ----------------

@csrf_exempt
def get_payments(request):
    if request.method == 'GET':
        payments = list(Payment.objects.values())
        return create_response(200, "Payments fetched successfully", payments)
    return create_response(405, "Method not allowed")

@csrf_exempt
def add_payment(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            booking = Booking.objects.get(pk=data['booking_id'])
            customer = Customer.objects.get(pk=data['customer_id'])
            
            payment = Payment.objects.create(
                booking_id=booking,
                customer_name=customer,
                amount=data['amount'],
                payment_method=data['payment_method'],
                payment_status=data.get('payment_status', 'Success'),
                transaction_id=data.get('transaction_id', 'txn_' + str(booking.booking_id))
            )
            
            # Update booking status
            booking.ride_status = 'Completed'
            booking.save()
            
            return create_response(201, "Payment created successfully", {"payment_id": payment.payment_id})
        except Booking.DoesNotExist:
            return create_response(404, "Booking not found")
        except Customer.DoesNotExist:
            return create_response(404, "Customer not found")
        except Exception as e:
            return create_response(400, f"Error creating payment: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def update_payment(request, id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
            payment = Payment.objects.get(pk=id)
            for key, value in data.items():
                if key == 'booking_id':
                    payment.booking_id = Booking.objects.get(pk=value)
                elif key == 'customer_id':
                    payment.customer_name = Customer.objects.get(pk=value)
                else:
                    setattr(payment, key, value)
            payment.save()
            return create_response(200, "Payment updated successfully")
        except Payment.DoesNotExist:
            return create_response(404, "Payment not found")
        except (Booking.DoesNotExist, Customer.DoesNotExist):
            return create_response(404, "Booking or Customer not found")
        except Exception as e:
            return create_response(400, f"Error updating payment: {str(e)}")
    return create_response(405, "Method not allowed")

@csrf_exempt
def delete_payment(request, id):
    if request.method == 'DELETE':
        try:
            payment = Payment.objects.get(pk=id)
            payment.delete()
            return create_response(200, "Payment deleted successfully")
        except Payment.DoesNotExist:
            return create_response(404, "Payment not found")
    return create_response(405, "Method not allowed")
