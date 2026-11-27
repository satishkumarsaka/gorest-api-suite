import requests

def test_create_user_with_invalid_token(api_config):
    base_url = api_config["base_url"]

    bad_headers = {
        "Authorization": "Bearer invalid_token_12345",
        "Content-Type": "application/json"
    }

    payload = {
        "name": "Invalid Token User",
        "email": "invalid.token@example.com",
        "gender": "male",
        "status": "active"
    }

    response = requests.post(base_url, headers=bad_headers, json=payload)
    assert response.status_code == 401

def test_delete_nonexistent_user(api_config):
    base_url = api_config["base_url"]
    headers = {"Authorization": api_config["headers"]["Authorization"]}

    nonexistent_id = 999999999999
    url = f"{base_url}/{nonexistent_id}"

    response = requests.delete(url, headers=headers)
    assert response.status_code == 404