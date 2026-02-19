import os
import hmac
import hashlib
from dataclasses import dataclass

PBKDF2_ITERS = 200_000
DKLEN = 32

@dataclass(frozen=True)
class PasswordRecord:
    hash_hex: str
    salt_hex: str

class PasswordHasher:
    def hash(self, password: str) -> PasswordRecord:
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters.")
        salt = os.urandom(16)
        dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERS, dklen=DKLEN)
        return PasswordRecord(hash_hex=dk.hex(), salt_hex=salt.hex())

    def verify(self, password: str, salt_hex: str, hash_hex: str) -> bool:
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
        dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERS, dklen=DKLEN)
        return hmac.compare_digest(dk, expected)
