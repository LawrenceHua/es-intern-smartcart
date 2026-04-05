"""Tests for SmartCart API."""
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200

def test_home():
    r = client.get("/")
    assert r.status_code == 200
    assert "SmartCart" in r.text
