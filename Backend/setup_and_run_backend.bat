@echo off
echo ===================================================
echo Taxi Booking Application - Backend Setup and Run
echo ===================================================

echo 1. Creating Virtual Environment (if not exists)...
if not exist venv (
    python -m venv venv
)

echo 2. Activating Virtual Environment...
call venv\Scripts\activate.bat

echo 3. Installing Requirements...
pip install -r requirements.txt

echo 4. Applying Database Migrations...
python manage.py makemigrations taxi_booking
python manage.py migrate

echo 5. Starting Django Development Server...
echo The backend API will be available at http://localhost:8000/
python manage.py runserver

pause
