import requests

url = "https://fake-json-api.mock.beeceptor.com/users"
response = requests.get(url=url)
print("Status Code:", response.status_code)
print("Raw Response:", response.text[:200])
print(response.json())

url = "http://localhost:9090"
response = requests.get(url=url)
print("Status Code:", response.status_code)