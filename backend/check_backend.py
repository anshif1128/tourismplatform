"""
Quick script to check if backend is running and database is accessible
"""
import requests
import sys

def check_backend():
    base_url = "http://localhost:5000"
    
    print("Checking backend server...")
    print("=" * 50)
    
    # Check health endpoint
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        print(f"✓ Health check: {response.status_code}")
        print(f"  Response: {response.json()}")
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to backend server")
        print(f"  Make sure Flask server is running on {base_url}")
        print("  Run: cd backend && python app.py")
        return False
    except Exception as e:
        print(f"✗ Health check failed: {str(e)}")
        return False
    
    # Try registration endpoint
    print("\nTesting registration endpoint...")
    try:
        test_data = {
            "username": "test_user_check",
            "email": "test@example.com",
            "password": "testpass123"
        }
        response = requests.post(f"{base_url}/api/auth/register", json=test_data, timeout=5)
        print(f"✓ Registration endpoint: {response.status_code}")
        if response.status_code == 201:
            print("  ✓ Registration successful")
        elif response.status_code == 400:
            data = response.json()
            print(f"  ⚠ {data.get('error', 'Bad request')}")
            if 'already exists' in data.get('error', '').lower():
                print("  (This is expected if test user exists)")
        else:
            print(f"  Response: {response.text[:200]}")
    except Exception as e:
        print(f"✗ Registration test failed: {str(e)}")
        return False
    
    print("\n" + "=" * 50)
    print("Backend appears to be running correctly!")
    return True

if __name__ == '__main__':
    try:
        check_backend()
    except KeyboardInterrupt:
        print("\n\nCheck cancelled.")
        sys.exit(0)
