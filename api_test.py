import requests
import json

response = requests.get("https://api.github.com")

print(response.status_code)
print(response.json().keys)
