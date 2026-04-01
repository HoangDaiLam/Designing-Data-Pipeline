"""
auth.py
-------
Handles all authentication logic for the Tasklist Application.
Provides:
  - Password hashing with hashlib (SHA-256 + salt)
  - Password verification
  - User registration
  - User login validation
"""

import hashlib
import os
import database


# ──────────────────────────────────────────────
#  PASSWORD HASHING  (hashlib with salt)
# ──────────────────────────────────────────────

def _hash_password(plain_password: str, salt: str | None = None) -> str:
    """
    Hashes a plain-text password using SHA-256 with a random salt.
    The salt is prepended to the hash, separated by '$', so it can be
    stored and later retrieved for verification.

    Format stored: <hex_salt>$<hex_hash>

    Args:
        plain_password (str): The user's raw password.
        salt           (str): Optional hex salt string. If None, a new
                              16-byte random salt is generated.

    Returns:
        str: The salted hash string in the format '<salt>$<hash>'.
    """
    if salt is None:
        # Generate a fresh cryptographic salt
        salt = os.urandom(16).hex()

    # Combine salt + password, then hash with SHA-256
    salted_input = (salt + plain_password).encode("utf-8")
    password_hash = hashlib.sha256(salted_input).hexdigest()

    return f"{salt}${password_hash}"


def _verify_password(plain_password: str, stored_hash: str) -> bool:
    """
    Verifies a plain-text password against a previously stored hash.

    Args:
        plain_password (str): The raw password the user supplied at login.
        stored_hash    (str): The '<salt>$<hash>' string from the database.

    Returns:
        bool: True if the password matches, False otherwise.
    """
    try:
        salt, _ = stored_hash.split("$", 1)
        # Re-hash the supplied password with the stored salt
        rehashed = _hash_password(plain_password, salt=salt)
        return rehashed == stored_hash
    except ValueError:
        # Malformed stored hash
        return False


# ──────────────────────────────────────────────
#  PUBLIC AUTH FUNCTIONS
# ──────────────────────────────────────────────

def register_user(username: str, plain_password: str) -> tuple[bool, str]:
    """
    Registers a new user by hashing their password and persisting the
    record to the database.

    Args:
        username       (str): Desired username (must be unique).
        plain_password (str): Raw password chosen by the user.

    Returns:
        tuple[bool, str]: (True, "success message") on success,
                          (False, "error message") on failure.
    """
    # Basic input validation
    username = username.strip()
    if not username:
        return False, "Username cannot be empty."
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if not plain_password:
        return False, "Password cannot be empty."
    if len(plain_password) < 4:
        return False, "Password must be at least 4 characters."

    # Check if username is already taken
    existing = database.get_user_by_username(username)
    if existing is not None:
        return False, f"Username '{username}' is already taken."

    # Hash and store
    hashed = _hash_password(plain_password)
    success = database.create_user(username, hashed)

    if success:
        return True, f"Account '{username}' created successfully."
    else:
        return False, "Registration failed. Please try again."


def login_user(username: str, plain_password: str):
    """
    Validates a login attempt by looking up the user and comparing
    the supplied password against the stored hash.

    Args:
        username       (str): The username supplied at the login screen.
        plain_password (str): The raw password supplied at the login screen.

    Returns:
        tuple[sqlite3.Row | None, str]:
            - (user_row, "")        on successful authentication.
            - (None, "error msg")   on failure.
    """
    username = username.strip()

    if not username or not plain_password:
        return None, "Username and password are required."

    # Look up the user
    user = database.get_user_by_username(username)
    if user is None:
        return None, "Invalid username or password."

    # Verify the password
    if not _verify_password(plain_password, user["password"]):
        return None, "Invalid username or password."

    return user, ""