import requests

# Base URL of your FastAPI server
BASE_URL = "http://localhost:8000"

# Test credentials (ensure these exist in your database)
TEST_USERNAME = "user@example.com"
TEST_PASSWORD = "Test1@password"

def test_chat_flow():
    # Step 1: Log in and get JWT token
    login_response = requests.post(
        f"{BASE_URL}/session",
        json={"username": TEST_USERNAME, "password": TEST_PASSWORD},
    )
    assert login_response.status_code == 200, f"Login failed: {login_response.text}"
    jwt_token = login_response.json().get("access_token")
    assert jwt_token, "No JWT token returned"

    print("Login successful. JWT token retrieved.")

    # Step 2: Create a session
    session_response = requests.post(
        f"{BASE_URL}/session",
        headers={"Authorization": f"Bearer {jwt_token}"},
    )
    assert session_response.status_code == 200, f"Session creation failed: {session_response.text}"
    session_data = session_response.json()
    session_id = session_data.get("session_id")
    assert session_id, "No session_id returned"

    print(f"Session created successfully. Session ID: {session_id}")

    # Step 3: Send a message to the LLM
    chat_response = requests.post(
        f"{BASE_URL}/chat",
        headers={"Authorization": f"Bearer {jwt_token}"},
        json={
            "messages": [
                {"role": "user", "content": "Hello, how can you help me?"}
            ]
        },
    )
    assert chat_response.status_code == 200, f"Chat failed: {chat_response.text}"
    chat_result = chat_response.json()

    print("Chat successful. Response received:")
    print(chat_result)

if __name__ == "__main__":
    test_chat_flow()