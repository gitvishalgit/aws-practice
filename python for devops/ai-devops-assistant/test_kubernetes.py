
from pathlib import Path
from kubernetes import client

BASE_DIR = Path(__file__).resolve().parent

config = client.Configuration()
config.host = "https://127.0.0.1:18443"
config.verify_ssl = True
config.ssl_ca_cert = str(BASE_DIR / "minikube-ca.crt")
config.assert_hostname = "localhost"

token = (BASE_DIR / "devops-monitor.token").read_text().strip()

config.api_key = {"authorization": f"Bearer {token}"}

api = client.CoreV1Api(client.ApiClient(config))

try:
    pods = api.list_pod_for_all_namespaces()

    print("Kubernetes connection successful!")
    for pod in pods.items:
        print(
            f"Namespace: {pod.metadata.namespace} | "
            f"Pod: {pod.metadata.name} | "
            f"Status: {pod.status.phase}"
        )

except Exception as error:
    print("Kubernetes connection failed:", error)
