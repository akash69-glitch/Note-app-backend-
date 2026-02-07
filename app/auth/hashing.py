from passlib.hash import argon2

async def hashing_password(password: str) -> str:
    return argon2.hash(password)

async def verify_password(new_pass: str, original_pass: str):
    return argon2.verify(new_pass, original_pass)