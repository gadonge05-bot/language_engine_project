# Language Engine Project

영어 문장 조립 학습 엔진의 초기 프로토타입.

## Run locally
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs for API testing.

## Deployment
Use a separate systemd service and Nginx reverse proxy with HTTPS. Verify existing server configuration before making changes.

## Authentication
Not implemented yet. Before adding private user data, implement Argon2id password hashing, PostgreSQL, short-lived access tokens and revocable refresh sessions. Store secrets outside Git. This prototype has public demo endpoints only.
