import hashlib
import hmac

# Fixed salt (or per-user salt if you store one)
SALT = b"my_super_secret_salt"

def hash_password(password: str) -> str:
    # SHA-256 + HMAC
    return hmac.new(SALT, password.encode('utf-8'), hashlib.sha256).hexdigest()

def verify_password(password: str, password_hash: str) -> bool:
    return hmac.compare_digest(
        hash_password(password),
        password_hash
    )
