import requests

# 1. Move your configuration to the top or a fixture
URL = "https://echo.free.beeceptor.com/validate-address"
PAYLOAD = {
    "address": {
        "regionCode": "US",
        "locality": "Mountain View",
        "administrativeArea": "CA",
        "postalCode": "94043",
        "addressLines": ["1600 Amphitheatre Pkwy"]
    },
    "enableUspsCass": True
}

def test_validate_address_returns_success():
    """Test that the address validation API returns a 200 OK status code"""
    
    # Act: Send the request
    response = requests.post(URL, json=PAYLOAD)
    
    # Assert: Verify the status code is exactly 200
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

def test_validate_address_contains_data():
    """Test that the response body is not empty and contains echoed data"""
    
    # Act: Send the request and parse JSON
    response = requests.post(URL, json=PAYLOAD)
    response_data = response.json()
    
    # Assert: Verify that the response contains our sent data structure
    assert "address" in response_data, "Response is missing the 'address' object"
    assert response_data["address"]["locality"] == "Mountain View"