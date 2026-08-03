from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)

password = "Hello123"

hashed = hash_password(password)
print("Hashed:", hashed)

print("Verified:", verify_password(password, hashed))

token = create_access_token("1")
print("Token:", token)