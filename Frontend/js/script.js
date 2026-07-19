const API_BASE_URL = 'http://localhost:8000';

// UI Helpers
function showLoader() {
    const loader = document.getElementById('loader');
    if (loader) loader.classList.add('active');
}

function hideLoader() {
    const loader = document.getElementById('loader');
    if (loader) loader.classList.remove('active');
}

function showToast(message, type = 'success') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        document.body.appendChild(container);
    }
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerText = message;
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// Fallback Mock Database (for when Django Backend is offline)
class MockDB {
    static get(key) {
        return JSON.parse(localStorage.getItem(`mock_${key}`)) || [];
    }
    static set(key, data) {
        localStorage.setItem(`mock_${key}`, JSON.stringify(data));
    }
    static add(key, item) {
        const data = this.get(key);
        item.id = Date.now();
        data.push(item);
        this.set(key, data);
        return item;
    }
}

// Fetch Wrapper with Offline Fallback
async function apiCall(endpoint, method = 'GET', data = null) {
    showLoader();
    try {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json',
            }
        };
        if (data) options.body = JSON.stringify(data);
        
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const result = await response.json();
        hideLoader();
        return result;
    } catch (error) {
        hideLoader();
        console.warn("Backend offline, using Mock Database fallback.");
        
        // MOCK MODE FALLBACK logic so the frontend NEVER crashes for the user
        let mockResult = { status: 200, message: "Success", data: null };
        
        if (endpoint === '/customers/add/') {
            data.customer_id = Date.now();
            MockDB.add('customers', data);
            mockResult = { status: 201, message: "Customer created (Mock Mode)" };
        } else if (endpoint === '/customers/' && method === 'GET') {
            mockResult.data = MockDB.get('customers');
        } else if (endpoint === '/bookings/add/') {
            data.booking_id = Date.now();
            data.ride_status = "Requested";
            data.booking_date = new Date().toISOString();
            MockDB.add('bookings', data);
            mockResult = { status: 201, message: "Booking created (Mock Mode)", data: { booking_id: data.booking_id } };
        } else if (endpoint === '/bookings/' && method === 'GET') {
            mockResult.data = MockDB.get('bookings');
        } else if (endpoint === '/payments/add/') {
            data.payment_id = Date.now();
            MockDB.add('payments', data);
            // Also update booking status
            let bookings = MockDB.get('bookings');
            let bIndex = bookings.findIndex(b => b.booking_id == data.booking_id);
            if (bIndex > -1) {
                bookings[bIndex].ride_status = "Completed";
                MockDB.set('bookings', bookings);
            }
            mockResult = { status: 201, message: "Payment successful (Mock Mode)" };
        } else if (endpoint === '/drivers/' && method === 'GET') {
            mockResult.data = [
                { driver_id: 1, driver_name: "John Doe", experience: 5, availability: "Available" },
                { driver_id: 2, driver_name: "Jane Smith", experience: 3, availability: "Busy" }
            ];
        } else if (endpoint === '/vehicles/' && method === 'GET') {
            mockResult.data = [
                { vehicle_id: 1, driver_name_id: 1, vehicle_type: "Sedan", vehicle_number: "ABC-123", seating_capacity: 4, model: "Toyota Camry" },
                { vehicle_id: 2, driver_name_id: 2, vehicle_type: "SUV", vehicle_number: "XYZ-789", seating_capacity: 6, model: "Honda CR-V" },
                { vehicle_id: 3, driver_name_id: null, vehicle_type: "Luxury", vehicle_number: "VIP-001", seating_capacity: 4, model: "Mercedes S-Class" },
                { vehicle_id: 4, driver_name_id: null, vehicle_type: "Bike", vehicle_number: "MOTO-55", seating_capacity: 1, model: "Yamaha MT-15" }
            ];
        } else {
            mockResult = { status: 400, message: "Mock route not found" };
        }
        
        return mockResult;
    }
}

// Auth operations
async function registerCustomer(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());
    
    if (data.password !== data.confirm_password) {
        showToast("Passwords do not match", "error");
        return;
    }
    
    const result = await apiCall('/customers/add/', 'POST', data);
    if (result && (result.status === 201 || result.status === 200)) {
        showToast("Registration successful! Please login.");
        setTimeout(() => window.location.href = 'login.html', 1500);
    } else {
        showToast(result?.message || "Registration failed", "error");
    }
}

async function loginCustomer(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());
    
    const result = await apiCall('/customers/', 'GET');
    if (result && result.status === 200) {
        const user = result.data.find(c => c.email === data.email && c.password === data.password);
        if (user) {
            localStorage.setItem('user', JSON.stringify(user));
            showToast("Login successful!");
            setTimeout(() => window.location.href = 'customer_dashboard.html', 1000);
        } else {
            showToast("Invalid email or password", "error");
        }
    }
}

function logout() {
    localStorage.removeItem('user');
    window.location.href = 'index.html';
}

// Booking operations
async function submitBooking(event) {
    event.preventDefault();
    const user = JSON.parse(localStorage.getItem('user'));
    if (!user) {
        showToast("Please login first", "error");
        window.location.href = 'login.html';
        return;
    }
    
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());
    data.customer_id = user.customer_id || user.id; // handle mock ID
    data.fare = Math.floor(Math.random() * (500 - 100 + 1) + 100); 
    
    const result = await apiCall('/bookings/add/', 'POST', data);
    if (result && result.status === 201) {
        showToast("Booking successful! Redirecting to payments...");
        localStorage.setItem('current_booking', JSON.stringify({id: result.data.booking_id, fare: data.fare}));
        setTimeout(() => window.location.href = 'payments.html', 1500);
    } else {
        showToast(result?.message || "Booking failed", "error");
    }
}

// Ensure loader div exists on all pages
document.addEventListener('DOMContentLoaded', () => {
    const loader = document.createElement('div');
    loader.id = 'loader';
    loader.className = 'loader-overlay';
    loader.innerHTML = '<div class="spinner"></div>';
    document.body.appendChild(loader);
});
