# Ride Sharing API (Django REST Framework)

A basic ride-sharing backend system built using Django and Django REST Framework.

This project allows users to register, login, create rides, and simulate driver assignment with features like status updates and location tracking.

---

## Features

### User API
- Register user (rider or driver)
- Login user using token authentication
- Logout user

### Ride API
- Create ride request
- View ride details
- List all rides

### Ride Status Updates
- requested
- accepted
- in_progress
- completed
- cancelled

### Real-time Tracking
- Update current location
- Simulates tracking via API calls

### Ride Matching
- Manual: driver accepts ride
- Automatic: matches based on pickup location
- Fallback to first available ride

### Testing
- API tests using DRF APITestCase
- Covers ride creation, acceptance, status updates, and matching

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

---

## Installation

```bash
git clone <your-repo-url>
cd RideSharingAPI
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Run Project

```bash
python manage.py migrate
python manage.py runserver
```

---

## Authentication

Use token authentication in headers:

```
Authorization: Token <your_token>
```

---

## API Endpoints

### User
- POST /users/register/
- POST /users/login/
- POST /users/logout/

### Rides
- GET /rides/
- POST /rides/
- GET /rides/{id}/

### Custom Actions
- POST /rides/{id}/accept_ride/
- POST /rides/{id}/update_status/
- POST /rides/{id}/update_location/
- POST /rides/auto_match/

---

## Example Flow

1. User registers as rider
2. Rider creates a ride
3. Driver logs in
4. Driver accepts ride or uses auto match
5. Ride status updates
6. Location updates simulate tracking

---

## Design Approach

- Used DRF ViewSets to reduce boilerplate
- Token-based authentication
- Role-based logic for rider and driver
- Clean modular structure (models, serializers, views, urls)

---

## Run Tests

```bash
python manage.py test
```

---

## Notes

- Matching is simulated using pickup location
- Can be extended using GPS-based matching

---

## Author

Harikrishnan M B