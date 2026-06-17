import jwt

payload = {
    "user_id": 1,
    "role": "admin"
}

token = jwt.encode(payload, "secret", algorithm="HS256")

print(token)
