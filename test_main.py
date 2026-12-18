from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_valid_pincode_returns_city():
    response = client.get("/pincode/110001")
    assert response.status_code == 200
    assert response.json()["city"] == "New Delhi"


def test_short_pincode_is_rejected():
    response = client.get("/pincode/123")
    assert response.status_code == 400
    assert response.json()["error"] == "INVALID_PINCODE"


def test_letters_in_pincode_are_rejected():
    response = client.get("/pincode/abcdef")
    assert response.status_code == 400
    assert response.json()["error"] == "INVALID_PINCODE"


def test_unknown_pincode_is_not_found():
    response = client.get("/pincode/999999")
    assert response.status_code == 404
    assert response.json()["error"] == "PINCODE_NOT_FOUND"


def test_bulk_lookup_splits_found_and_missing():
    response = client.post("/pincode/bulk", json={"pincodes": ["110001", "999999"]})
    body = response.json()
    assert response.status_code == 200
    assert body["found"] == 1
    assert body["not_found"] == 1
    assert body["missing"] == ["999999"]


def test_bulk_lookup_rejects_bad_pincode():
    response = client.post("/pincode/bulk", json={"pincodes": ["110001", "abc"]})
    assert response.status_code == 400
    assert response.json()["error"] == "INVALID_PINCODE"


def test_valid_pincode_returns_all_fields():
    body = client.get("/pincode/110001").json()
    assert set(body) == {"pincode", "city", "state", "district"}
    assert body["pincode"] == "110001"


def test_not_found_message_names_the_pincode():
    body = client.get("/pincode/999999").json()
    assert body["pincode"] == "999999"
    assert body["path"] == "/pincode/999999"


def test_bulk_lookup_rejects_empty_list():
    response = client.post("/pincode/bulk", json={"pincodes": []})
    assert response.status_code == 400


def test_bulk_lookup_rejects_more_than_20():
    response = client.post("/pincode/bulk", json={"pincodes": ["110001"] * 21})
    assert response.status_code == 400
