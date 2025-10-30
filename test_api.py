import requests
import json

def test_api():
    base_url = "http://localhost:8000"
    
    # Probar endpoint principal
    try:
        response = requests.get(base_url)
        print(f"GET / - Status: {response.status_code}")
        print(f"Response: {response.json()}")
        print()
    except Exception as e:
        print(f"Error probando /: {e}")
    
    # Probar health check
    try:
        response = requests.get(f"{base_url}/health")
        print(f"GET /health - Status: {response.status_code}")
        print(f"Response: {response.json()}")
        print()
    except Exception as e:
        print(f"Error probando /health: {e}")
    
    # Probar documentación
    try:
        response = requests.get(f"{base_url}/docs")
        print(f"GET /docs - Status: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type')}")
        print()
    except Exception as e:
        print(f"Error probando /docs: {e}")

if __name__ == "__main__":
    print("Probando la API del Microservicio Académico...")
    print("=" * 50)
    test_api()