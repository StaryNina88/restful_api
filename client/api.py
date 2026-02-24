from http.client import responses

import requests

response = requests.get('https://api.restful-api.dev/objects')
print(response.json())
