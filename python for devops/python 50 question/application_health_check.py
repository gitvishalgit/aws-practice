import requests

url = "https://pjsofttech.com"

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("Application is healthy")
    else:
        print("Application is unhealthy")

except requests.RequestException as error:
    print("Health check failed:", error)