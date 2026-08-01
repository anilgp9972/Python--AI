import json

import requests
url="https://dummyjson.com/quotes/random"
response=requests.get(url)
print(response.json())