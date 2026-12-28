import sys, os
# Add the Server directory to PYTHONPATH so relative imports in main.py work
sys.path.append('c:/Users/panka/Desktop/RideBookingSystem/Server')
os.environ.setdefault('DEV_MODE', 'true')  # ensure dev mode for cookie flags

from fastapi.testclient import TestClient
from main import app  # main.py resides in Server folder now on path

client = TestClient(app)

# Register driver (if not already)
reg_resp = client.post('/drivers/register', json={
    "name": "Test",
    "surname": "Driver",
    "email": "testdriver@example.com",
    "phone": "1234567890",
    "password": "password123",
    "address": "123 Main St",
    "licenceno": "DL12345"
})
print('Register status:', reg_resp.status_code)
print('Register body:', reg_resp.json())

# Login driver
login_resp = client.post('/drivers/login', json={
    "email": "testdriver@example.com",
    "password": "password123"
})
print('Login status:', login_resp.status_code)
print('Login body:', login_resp.json())
print('Set-Cookie headers (login):')
for hdr, val in login_resp.headers.items():
    if hdr.lower() == 'set-cookie':
        print(val)

# Extract cookies from login response
cookies = login_resp.cookies
# Refresh token using cookie from previous response
refresh_resp = client.post('/drivers/refresh', cookies=cookies)
print('Refresh status:', refresh_resp.status_code)
print('Refresh body:', refresh_resp.json())
print('Set-Cookie headers (refresh):')
for hdr, val in refresh_resp.headers.items():
    if hdr.lower() == 'set-cookie':
        print(val)
