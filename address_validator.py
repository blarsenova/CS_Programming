
import json
import requests

def main():
    # 1. Define the endpoint (Using the working mock URL)
    url = "https://echo.free.beeceptor.com/validate-address"

    # 2. Define your payload as a native Python dictionary
    payload = {
        "address": {
            "regionCode": "US",
            "locality": "Mountain View",
            "administrativeArea": "CA",
            "postalCode": "94043",
            "addressLines": ["1600 Amphitheatre Pkwy"]
        },
        "enableUspsCass": True  # Note: Python uses 'True', JSON uses 'true'
    }

    # 3. Define the headers
    headers = {
        "Content-Type": "application/json"
    }

    try:
        # 4. Send the POST request
        # Using json=payload automatically handles converting the dict to a JSON string
        response = requests.post(url, json=payload, headers=headers)

        # 5. Print the results
        print(f"Status Code: {response.status_code}")
        print("Response Body:")
        
        # response.json() automatically parses the response string into a clean Python dictionary/JSON format
        print(json.dumps(response.json(), indent=2))

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()