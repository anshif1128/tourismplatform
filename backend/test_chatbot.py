"""
Quick test script for the chatbot endpoint
"""
import requests
import json

def test_chatbot():
    base_url = "http://localhost:5000"
    
    print("Testing Chatbot Endpoint")
    print("=" * 60)
    
    # Test 1: Simple message
    print("\n1. Testing simple message...")
    try:
        response = requests.post(
            f"{base_url}/api/chatbot",
            json={
                "message": "Tell me about Tamil Nadu destinations",
                "language": "en",
                "context": []
            },
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        print(f"   Status Code: {response.status_code}")
        print(f"   Response: {response.text[:200]}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ Success! Response: {data.get('response', '')[:100]}...")
        else:
            print(f"   ✗ Error: {response.status_code}")
            print(f"   Response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("   ✗ Cannot connect to server. Make sure Flask is running.")
        return
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
    
    # Test 2: With context
    print("\n2. Testing with context...")
    try:
        response = requests.post(
            f"{base_url}/api/chatbot",
            json={
                "message": "Tell me more",
                "language": "en",
                "context": [
                    {"role": "user", "content": "Hello"},
                    {"role": "assistant", "content": "Hi! How can I help?"}
                ]
            },
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            print(f"   ✓ Success!")
        else:
            print(f"   ✗ Error: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
    
    print("\n" + "=" * 60)

if __name__ == '__main__':
    test_chatbot()
