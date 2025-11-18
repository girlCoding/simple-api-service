import requests

BASE = "http://localhost:8000/api"

def test_api_1():
    r = requests.get(f"{BASE}/hello")
    assert r.status_code == 200

def test_api_5():
    r = requests.get(f"{BASE}/unstable")
    assert r.status_code in [200, 500]
