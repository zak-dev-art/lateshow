import requests
import json

BASE_URL = "http://localhost:5555"

def test_get_episodes():
    print("\n=== Testing GET /episodes ===")
    response = requests.get(f"{BASE_URL}/episodes")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_get_episode_by_id():
    print("\n=== Testing GET /episodes/1 ===")
    response = requests.get(f"{BASE_URL}/episodes/1")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_get_episode_not_found():
    print("\n=== Testing GET /episodes/999 (Not Found) ===")
    response = requests.get(f"{BASE_URL}/episodes/999")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 404

def test_get_guests():
    print("\n=== Testing GET /guests ===")
    response = requests.get(f"{BASE_URL}/guests")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_create_appearance():
    print("\n=== Testing POST /appearances ===")
    data = {
        "rating": 5,
        "episode_id": 2,
        "guest_id": 3
    }
    response = requests.post(
        f"{BASE_URL}/appearances",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 201

def test_create_appearance_invalid():
    print("\n=== Testing POST /appearances (Invalid Rating) ===")
    data = {
        "rating": 10,  # Invalid - should be 1-5
        "episode_id": 2,
        "guest_id": 3
    }
    response = requests.post(
        f"{BASE_URL}/appearances",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 400

def run_all_tests():
    print("=" * 60)
    print("Starting API Tests")
    print("=" * 60)
    
    tests = [
        ("GET /episodes", test_get_episodes),
        ("GET /episodes/:id", test_get_episode_by_id),
        ("GET /episodes/:id (Not Found)", test_get_episode_not_found),
        ("GET /guests", test_get_guests),
        ("POST /appearances", test_create_appearance),
        ("POST /appearances (Invalid)", test_create_appearance_invalid),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            passed = test_func()
            results.append((name, "✓ PASSED" if passed else "✗ FAILED"))
        except Exception as e:
            results.append((name, f"✗ ERROR: {str(e)}"))
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    for name, result in results:
        print(f"{name}: {result}")
    
    passed = sum(1 for _, result in results if "PASSED" in result)
    total = len(results)
    print(f"\nTotal: {passed}/{total} tests passed")

if __name__ == "__main__":
    run_all_tests()