import requests
from utils.data_loader import load_api_payloads

BASE_API="https://reqres.in/api"

def test_get_users(logger):
    resp=requests.get(f"{BASE_API}/users?page=2")
    assert resp.status_code==200
    assert "data" in resp.json()

def test_create_user(logger):
    payload=load_api_payloads()["create_user"]
    resp=requests.post(f"{BASE_API}/users", json=payload)
    assert resp.status_code==201
    assert resp.json()["name"]==payload["name"]

def test_delete_user(logger):
    resp=requests.delete(f"{BASE_API}/users/2")
    assert resp.status_code==204
