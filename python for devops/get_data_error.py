import requests

url = "http://localhost:8080/actuator/health"

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("Application is healthy")
    else:
        print("Application is unhealthy")

except requests.RequestException as error:
    print(f"Application connection failed:", error)