import requests

services = {
    "Frontend": "http://localhost:3000",
    "Backend": "http://localhost:8080",
    "Monitoring": "http://localhost:9090",
}

for name, url in services.items():
    try:
        response = requests.get(url, timeout=5)
        if response.ok:
            print(f"{name} is UP (Status: {response.status_code})")
        else:
            print(f"{name} is DOWN (Status: {response.status_code})")

    except requests.exceptions.ConnectionError:
        print(f"{name} is DOWN (Connection failed: Nothing running at {url})")
    except requests.RequestException as error:
        print(f"{name} is DOWN (Error: {error})")
