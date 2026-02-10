#!/usr/bin/env python
"""Test API endpoints used by script.js"""
import requests
import json

BASE_URL = "http://localhost:8000"
session = requests.Session()

print("=" * 60)
print("Testing Yenz Car Rentals API Endpoints")
print("=" * 60)

# Test 1: GET /api/auth/current-user (unauthenticated)
print("\n1. GET /api/auth/current-user (unauthenticated)")
resp = session.get(f"{BASE_URL}/api/auth/current-user")
print(f"   Status: {resp.status_code}")
if resp.status_code == 204:
    print("   ✓ Returns 204 (no user) as expected")
else:
    print(f"   Content: {resp.text}")

# Test 2: POST /api/auth/register
print("\n2. POST /api/auth/register")
register_data = {
    "email": "test@example.com",
    "name": "Test User",
    "phone": "555-1234",
    "password": "test123"
}
resp = session.post(f"{BASE_URL}/api/auth/register", json=register_data)
print(f"   Status: {resp.status_code}")
print(f"   Response: {resp.json()}")
if resp.status_code == 200:
    print("   ✓ Registration successful")

# Test 3: POST /api/auth/login
print("\n3. POST /api/auth/login")
login_data = {"email": "test@example.com", "password": "test123"}
resp = session.post(f"{BASE_URL}/api/auth/login", json=login_data)
print(f"   Status: {resp.status_code}")
if resp.status_code == 200:
    user_info = resp.json().get('user', {})
    print(f"   ✓ Login successful: {user_info.get('email')} ({user_info.get('role')})")
else:
    print(f"   Response: {resp.text}")

# Test 4: GET /api/auth/current-user (authenticated)
print("\n4. GET /api/auth/current-user (authenticated)")
resp = session.get(f"{BASE_URL}/api/auth/current-user")
print(f"   Status: {resp.status_code}")
if resp.status_code == 200:
    user_info = resp.json()
    print(f"   ✓ Current user: {user_info.get('email')} ({user_info.get('role')})")
else:
    print(f"   Response: {resp.text}")

# Test 5: POST /api/session/selected-car
print("\n5. POST /api/session/selected-car")
car_data = {
    "name": "Toyota Innova",
    "price": "₱2,400/day",
    "specs": "7 seats, Automatic, Diesel"
}
resp = session.post(f"{BASE_URL}/api/session/selected-car", json=car_data)
print(f"   Status: {resp.status_code}")
print(f"   Response: {resp.json()}")
if resp.status_code == 200:
    print("   ✓ Session car selection saved")

# Test 6: GET /api/session/selected-car
print("\n6. GET /api/session/selected-car")
resp = session.get(f"{BASE_URL}/api/session/selected-car")
print(f"   Status: {resp.status_code}")
print(f"   Response: {resp.json()}")
if resp.status_code == 200:
    print("   ✓ Session car retrieval works")

# Test 7: GET /api/bookings
print("\n7. GET /api/bookings")
resp = session.get(f"{BASE_URL}/api/bookings")
print(f"   Status: {resp.status_code}")
data = resp.json()
print(f"   Count: {len(data)} bookings")
if resp.status_code == 200:
    print("   ✓ Bookings list endpoint works")

# Test 8: POST /api/auth/logout
print("\n8. POST /api/auth/logout")
resp = session.post(f"{BASE_URL}/api/auth/logout")
print(f"   Status: {resp.status_code}")
if resp.status_code == 200:
    print("   ✓ Logout successful")

print("\n" + "=" * 60)
print("API Verification Complete!")
print("=" * 60)
