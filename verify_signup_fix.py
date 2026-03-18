import requests
import json

def test_signup_flexible():
    url = "http://127.0.0.1:8000/auth/signup"
    headers = {'Content-Type': 'application/json'}
    
    cases = [
        {
            "name": "Correct Field",
            "payload": {"name": "Test1", "email": "test1@example.com", "password": "password123", "role": "admin"}
        },
        {
            "name": "Alias Field",
            "payload": {"name": "Test2", "email": "test2@example.com", "password": "password123", "role_id": "admin"}
        },
        {
            "name": "Short Password (Should Fail)",
            "payload": {"name": "Test3", "email": "test3@example.com", "password": "short", "role": "user"}
        }
    ]

    for case in cases:
        print(f"\n--- Testing: {case['name']} ---")
        response = requests.post(url, data=json.dumps(case['payload']), headers=headers)
        print(f"Status Code: {response.status_code}")
        try:
            print(json.dumps(response.json(), indent=2))
        except:
            print(response.text)

if __name__ == "__main__":
    test_signup_flexible()
