import os
import pytest
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture
def api_config():
    api_token = os.getenv("API_TOKEN")
    if not api_token:
        raise ValueError("API_TOKEN not found in .env")

    return {
        "base_url": "https://gorest.co.in/public/v2/users",
        "headers": {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }
    }