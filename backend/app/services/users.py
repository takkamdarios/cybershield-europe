"""Demo user directory with server-side password hashes only."""

from __future__ import annotations

import hashlib
import hmac
import secrets
from dataclasses import dataclass

from app.core.rbac import Role


def hash_password(password: str, *, salt: str | None = None) -> str:
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
    return f"pbkdf2_sha256${salt}${digest.hex()}"


def verify_password(password: str, password_hash: str) -> bool:
    try:
        algo, salt, expected = password_hash.split("$", 2)
    except ValueError:
        return False
    if algo != "pbkdf2_sha256":
        return False
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000).hex()
    return hmac.compare_digest(candidate, expected)


@dataclass(frozen=True)
class UserRecord:
    email: str
    role: Role
    password_hash: str
    display_name: str


# Hashes generated at import from DEMO passwords via settings bootstrap in auth module.
_USERS: dict[str, UserRecord] = {}


def bootstrap_users(default_password: str) -> None:
    """Populate in-memory users once. Password never returned by APIs."""
    global _USERS
    if _USERS:
        return
    specs = [
        ("ciso@eurotrans.example", Role.CISO, "EuroTrans CISO"),
        ("soc@eurotrans.example", Role.SOC_ANALYST, "SOC Analyst"),
        ("risk@eurotrans.example", Role.RISK_MANAGER, "Risk Manager"),
        ("net@eurotrans.example", Role.NETWORK_ENGINEER, "Network Engineer"),
        ("compliance@eurotrans.example", Role.COMPLIANCE_OFFICER, "Compliance Officer"),
        ("dpo@eurotrans.example", Role.DPO, "Data Protection Officer"),
    ]
    # Stable salts so tokens/tests remain reproducible within a process
    _USERS = {
        email: UserRecord(
            email=email,
            role=role,
            password_hash=hash_password(default_password, salt=f"eurotrans-{email}"),
            display_name=name,
        )
        for email, role, name in specs
    }


def authenticate(email: str, password: str) -> UserRecord | None:
    user = _USERS.get(email.lower())
    if user is None:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def get_user(email: str) -> UserRecord | None:
    return _USERS.get(email.lower())
