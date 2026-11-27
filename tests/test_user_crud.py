import requests
import pytest
from faker import Faker
from jsonschema import validate

fake = Faker()

USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"},
        "gender": {"type": "string"},
        "status": {"type": "string"}
    },
    "required": ["id", "name", "email", "gender", "status"]
}


@pytest.mark.parametrize("user_name", [fake.name() for _ in range(3)])
def test_create_update_delete_user(api_config, user_name):
    base_url = api_config["base_url"]
    headers = api_config["headers"]

    # Create
    payload = {
        "name": user_name,
        "email": fake.email(),
        "gender": "male",
        "status": "active"
    }
    response = requests.post(base_url, headers=headers, json=payload)
    assert response.status_code == 201

    created_user = response.json()
    validate(instance=created_user, schema=USER_SCHEMA)
    user_id = created_user["id"]

    # Update
    update_url = f"{base_url}/{user_id}"
    update_payload = {
        "name": f"{user_name} Updated",
        "email": created_user["email"],
        "gender": "male",
        "status": "active"
    }
    update_response = requests.put(update_url, headers=headers, json=update_payload)
    assert update_response.status_code == 200

    # Delete
    delete_headers = {"Authorization": headers["Authorization"]}
    delete_response = requests.delete(update_url, headers=delete_headers)
    assert delete_response.status_code == 204