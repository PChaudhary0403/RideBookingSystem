import sys, os
# Add project root to PYTHONPATH so that Server package can be imported
sys.path.append('c:/Users/panka/Desktop/RideBookingSystem')
# Ensure dev mode for cookie flags
os.environ.setdefault('DEV_MODE', 'true')

from fastapi.testclient import TestClient
from Server.main import app

client = TestClient(app)

# Register driver (ignore if already exists)
reg_resp = client.post('/drivers/register', json={
    "name": "Test",
    "surname": "Driver",
    "email": "testdriver@example.com",
    "phone": "1234567890",
    "password": "password123",
    "address": "123 Main St",
    "licenceno": "DL12345"
})
print('Register status', reg_resp.status_code)
print('Register body', reg_resp.json())

# Login driver
login_resp = client.post('/drivers/login', json={
    "email": "testdriver@example.com",
    "password": "password123"
})
print('Login status', login_resp.status_code)
print('Login body', login_resp.json())
print('Login Set-Cookie headers:')
for k, v in login_resp.headers.items():
    if k.lower() == 'set-cookie':
        print(v)

# Use the cookies from login to refresh token
cookies = login_resp.cookies
refresh_resp = client.post('/drivers/refresh', cookies=cookies)
print('Refresh status', refresh_resp.status_code)
print('Refresh body', refresh_resp.json())
print('Refresh Set-Cookie headers:')
for k, v in refresh_resp.headers.items():
    if k.lower() == 'set-cookie':
        print(v)

