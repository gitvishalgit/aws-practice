
import os
from pathlib import Path

from kubernetes import client
from langchain.tools import tool

BASE_DIR = Path(__file__).resolve().parent.parent

# Read the ServiceAccount token locally.
TOKEN = (BASE_DIR / "devops-monitor.token").read_text().strip()

# Configure secure connection through the SSH tunnel.
configuration = client.Configuration()
configuration.host = "https://127.0.0.1:18443"
configuration.verify_ssl = True
configuration.ssl_ca_cert = str(BASE_DIR / "minikube-ca.crt")
configuration.assert_hostname = "localhost"
configuration.api_key = {"authorization": f"Bearer {TOKEN}"}

api_client = client.ApiClient(configuration)

core_v1 = client.CoreV1Api(api_client)
apps_v1 = client.AppsV1Api(api_client)


@tool
def check_kubernetes_pods() -> str:
    """Get pod names, namespaces and statuses from Kubernetes."""

    pods = core_v1.list_pod_for_all_namespaces()

    if not pods.items:
        return "No Kubernetes pods found."

    results = []

    for pod in pods.items:
        results.append(
            f"Namespace: {pod.metadata.namespace}, "
            f"Pod: {pod.metadata.name}, "
            f"Status: {pod.status.phase}"
        )

    return "\n".join(results)


@tool
def check_kubernetes_deployments() -> str:
    """Get deployment status across Kubernetes namespaces."""

    deployments = apps_v1.list_deployment_for_all_namespaces()

    if not deployments.items:
        return "No deployments found."

    results = []

    for deployment in deployments.items:
        results.append(
            f"Namespace: {deployment.metadata.namespace}, "
            f"Deployment: {deployment.metadata.name}, "
            f"Ready: {deployment.status.ready_replicas or 0}/"
            f"{deployment.spec.replicas or 0}"
        )

    return "\n".join(results)


@tool
def check_kubernetes_nodes() -> str:
    """Get Kubernetes node names and readiness conditions."""

    nodes = core_v1.list_node()

    results = []

    for node in nodes.items:
        ready = next(
            (
                condition.status
                for condition in node.status.conditions
                if condition.type == "Ready"
            ),
            "Unknown",
        )

        results.append(
            f"Node: {node.metadata.name}, Ready: {ready}"
        )

    return "\n".join(results)
