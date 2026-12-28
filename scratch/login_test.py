import requests, json, os, sys
url = 'http://127.0.0.1:8000/drivers/login'
payload = {"email": "testdriver@example.com", "password": "password123"}
resp = requests.post(url, json=payload)
print('Status:', resp.status_code)
print('Set-Cookie headers:')
for k, v in resp.headers.items():
    if k.lower().startswith('set-cookie'):
        print(v)
print('Body:', resp.text)

