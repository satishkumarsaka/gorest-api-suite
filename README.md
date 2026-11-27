# gorest-api-suite

API test suite for [GoRest](https://gorest.co.in/) using:

- Python
- Pytest
- Requests
- Faker
- JSON Schema

## What this project covers

- Create, update, and delete a user (happy path)
- Schema validation on the create response
- Negative tests:
  - Invalid token (401)
  - Delete non-existent user (404)

## Project structure

- `conftest.py` — loads token from `.env` and provides the base config
- `tests/test_user_crud.py` — happy-path tests
- `tests/test_negative.py` — negative tests
- `.env` — stores the API token (not committed)

## Setup

1. Clone the repository
2. Create a `.env` file in the root and add your GoRest token:

   ```
   API_TOKEN=your_token_here
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run tests

```bash
python3 -m pytest tests/ -v
```