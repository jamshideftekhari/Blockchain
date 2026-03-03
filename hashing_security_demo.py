"""
=============================================================
  SECURING DATA WITH HASHING TECHNOLOGY
  A Python Demonstration for Lectures
=============================================================

SCENARIOS COVERED:
  1. Why plain-text password storage is dangerous
  2. Basic password hashing
  3. The problem with basic hashing (rainbow tables)
  4. Salted password hashing (the right way)
  5. File integrity verification (checksums)
  6. HMAC - verifying a message came from a trusted sender

No third-party libraries required - only Python's standard library.
=============================================================
"""

import hashlib
import hmac
import os
import secrets


DIVIDER = "=" * 60


def pause():
    """Press Enter to continue - useful during live demos."""
    input("\n  [Press Enter to continue...]\n")


# =============================================================
# SCENARIO 1: Plain-text password storage (DANGEROUS)
# =============================================================
# Many early (and unfortunately some modern) systems store
# passwords exactly as the user typed them.
# If the database is stolen, every password is immediately exposed.

def demo_plaintext_danger():
    print(DIVIDER)
    print("SCENARIO 1: PLAIN-TEXT STORAGE (THE WRONG WAY)")
    print(DIVIDER)

    # Simulated user database - passwords stored as-is
    user_db = {
        "alice": "sunshine123",
        "bob":   "ilovefootball",
        "carol": "password",       # very common weak password
    }

    print("\n  Simulated database (plain-text passwords):\n")
    print(f"  {'Username':<12} {'Password'}")
    print(f"  {'-'*12} {'-'*20}")
    for user, pwd in user_db.items():
        print(f"  {user:<12} {pwd}")

    print("\n  >> Attacker steals the database file...")
    print("  >> All passwords are instantly readable. No effort needed.")
    print("\n  RISK: A single data breach exposes EVERY user's password.")
    print("        Many people reuse passwords across multiple sites.")


# =============================================================
# SCENARIO 2: Basic hashing (better, but still vulnerable)
# =============================================================
# Instead of storing the password, store its hash.
# On login: hash the input and compare to the stored hash.

def hash_password_basic(password):
    return hashlib.sha256(password.encode()).hexdigest()

def demo_basic_hashing():
    print(DIVIDER)
    print("SCENARIO 2: BASIC HASHING (BETTER, BUT NOT ENOUGH)")
    print(DIVIDER)

    passwords = ["sunshine123", "ilovefootball", "password"]

    print("\n  Hashing passwords before storing them:\n")
    print(f"  {'Plain Text':<20} {'SHA-256 Hash'}")
    print(f"  {'-'*20} {'-'*40}")
    for pwd in passwords:
        h = hash_password_basic(pwd)
        print(f"  {pwd:<20} {h[:40]}...")

    print("\n  Login simulation:")
    stored_hash = hash_password_basic("sunshine123")
    attempt     = "sunshine123"
    match = hash_password_basic(attempt) == stored_hash
    print(f"    User types  : {attempt!r}")
    print(f"    Stored hash : {stored_hash[:30]}...")
    print(f"    Hash match  : {match}  --> login {'GRANTED' if match else 'DENIED'}")

    # The problem: rainbow tables
    print("\n  THE PROBLEM - Rainbow Tables:")
    print("    Attackers pre-compute hashes for millions of common passwords.")
    print("    'password' always hashes to the same value:")
    print(f"    {hash_password_basic('password')}")
    print("    A lookup table instantly reveals the original password.")


# =============================================================
# SCENARIO 3: Salted hashing (the right way)
# =============================================================
# A SALT is a random value added to the password before hashing.
# Even if two users have the same password, their hashes differ.
# Rainbow tables become useless because they'd need to be
# recomputed for every possible salt value.

def hash_password_salted(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)   # 16 random bytes -> 32-char hex string
    salted = salt + password
    hashed = hashlib.sha256(salted.encode()).hexdigest()
    return salt, hashed

def demo_salted_hashing():
    print(DIVIDER)
    print("SCENARIO 3: SALTED HASHING (THE RIGHT WAY)")
    print(DIVIDER)

    password = "password"   # deliberately weak - to show salting helps

    print(f"\n  Same password ('{password}') stored for three different users:\n")
    print(f"  {'User':<8} {'Salt (random)':<35} {'Hash stored'}")
    print(f"  {'-'*8} {'-'*35} {'-'*40}")

    for user in ["alice", "bob", "carol"]:
        salt, h = hash_password_salted(password)
        print(f"  {user:<8} {salt:<35} {h[:40]}...")

    print("\n  All three hashes are DIFFERENT even though the password is the same.")
    print("  A rainbow table is now useless - attackers must crack each hash separately.")

    print("\n  Login simulation with salt:\n")
    # Registering
    stored_salt, stored_hash = hash_password_salted("mySecretPass99")
    print(f"    [Register] Salt generated : {stored_salt}")
    print(f"    [Register] Hash stored    : {stored_hash[:40]}...")
    print(f"    (Both salt and hash are saved in the database)\n")

    # Correct login
    attempt = "mySecretPass99"
    _, check_hash = hash_password_salted(attempt, salt=stored_salt)
    match = check_hash == stored_hash
    print(f"    [Login]    User types     : {attempt!r}")
    print(f"    [Login]    Re-hashed      : {check_hash[:40]}...")
    print(f"    [Login]    Result         : {'GRANTED' if match else 'DENIED'}")

    # Wrong password
    attempt2 = "wrongpassword"
    _, check_hash2 = hash_password_salted(attempt2, salt=stored_salt)
    match2 = check_hash2 == stored_hash
    print(f"\n    [Login]    User types     : {attempt2!r}")
    print(f"    [Login]    Re-hashed      : {check_hash2[:40]}...")
    print(f"    [Login]    Result         : {'GRANTED' if match2 else 'DENIED'}")


# =============================================================
# SCENARIO 4: File integrity verification (checksums)
# =============================================================
# When you download software, the publisher often provides a
# SHA-256 checksum. You hash your downloaded file and compare.
# If even one byte differs, the hash will be completely different.

def hash_file_content(content_bytes):
    return hashlib.sha256(content_bytes).hexdigest()

def demo_file_integrity():
    print(DIVIDER)
    print("SCENARIO 4: FILE INTEGRITY VERIFICATION")
    print(DIVIDER)

    # Simulate a file as bytes
    original_content = b"Important contract: Alice agrees to pay Bob 500 USD."

    original_hash = hash_file_content(original_content)
    print(f"\n  Original file content : {original_content.decode()}")
    print(f"  SHA-256 checksum      : {original_hash}")

    # Simulate a man-in-the-middle tampering with the file
    tampered_content = b"Important contract: Alice agrees to pay Bob 5000 USD."
    tampered_hash    = hash_file_content(tampered_content)
    print(f"\n  Tampered file content : {tampered_content.decode()}")
    print(f"  SHA-256 checksum      : {tampered_hash}")

    print("\n  Integrity check:")
    if original_hash == tampered_hash:
        print("    Checksums MATCH - file is intact.")
    else:
        print("    Checksums DO NOT MATCH - file has been ALTERED!")
        print("    Even changing '500' to '5000' produces a completely different hash.")

    # Verify identical files produce identical checksums
    copy_content = b"Important contract: Alice agrees to pay Bob 500 USD."
    copy_hash    = hash_file_content(copy_content)
    print(f"\n  Identical copy checksum: {copy_hash}")
    print(f"  Matches original?       {copy_hash == original_hash}")


# =============================================================
# SCENARIO 5: HMAC - Message Authentication
# =============================================================
# A Hash-based Message Authentication Code (HMAC) proves that:
#   (a) the message was sent by someone who holds the secret key
#   (b) the message has not been modified in transit
#
# Used in: API authentication, JWT tokens, secure cookies.

def create_hmac(secret_key, message):
    return hmac.new(
        key    = secret_key.encode(),
        msg    = message.encode(),
        digestmod = hashlib.sha256
    ).hexdigest()

def demo_hmac():
    print(DIVIDER)
    print("SCENARIO 5: HMAC - MESSAGE AUTHENTICATION")
    print(DIVIDER)

    secret = "shared_secret_key_only_alice_and_bob_know"
    message = '{"user": "alice", "action": "transfer", "amount": 100}'

    print(f"\n  Secret key : (known only to sender and receiver)")
    print(f"  Message    : {message}")

    mac = create_hmac(secret, message)
    print(f"\n  HMAC (signature): {mac}")

    # Receiver verifies
    print("\n  Receiver verification:")
    received_message = message
    received_mac     = mac
    expected_mac     = create_hmac(secret, received_message)
    verified = hmac.compare_digest(expected_mac, received_mac)
    print(f"    Message authentic? {verified} --> {'TRUSTED' if verified else 'REJECTED'}")

    # Attacker tries to modify the message
    print("\n  Attacker intercepts and changes 'amount' to 9999:")
    forged_message = '{"user": "alice", "action": "transfer", "amount": 9999}'
    forged_mac     = create_hmac(secret, forged_message)
    # Attacker does not know the key, so they cannot produce a valid MAC.
    # They submit the original MAC with the changed message.
    forged_check = hmac.compare_digest(create_hmac(secret, forged_message), received_mac)
    print(f"    Forged message    : {forged_message}")
    print(f"    Original HMAC     : {received_mac[:30]}...")
    print(f"    HMAC for forgery  : {forged_mac[:30]}...")
    print(f"    Message authentic? {forged_check} --> {'TRUSTED' if forged_check else 'REJECTED'}")
    print("\n  Without the secret key an attacker cannot forge a valid HMAC.")


# =============================================================
# MAIN
# =============================================================
def main():
    print()
    print(DIVIDER)
    print("  SECURING DATA WITH HASHING TECHNOLOGY")
    print("  Python Security Demo - Beginner Level")
    print(DIVIDER)
    print("""
  This demo covers five real-world scenarios:
    1. Why plain-text password storage is dangerous
    2. Basic password hashing
    3. Salted hashing (the industry-standard approach)
    4. File integrity / checksum verification
    5. HMAC - proving a message is authentic and untampered
""")

    demo_plaintext_danger()
    pause()

    demo_basic_hashing()
    pause()

    demo_salted_hashing()
    pause()

    demo_file_integrity()
    pause()

    demo_hmac()

    print()
    print(DIVIDER)
    print("SUMMARY")
    print(DIVIDER)
    print("""
  Technique          | Protects Against
  -------------------+------------------------------------------
  Plain-text         | Nothing - do NOT use
  Basic hashing      | Casual snooping, but not rainbow tables
  Salted hashing     | Rainbow tables, precomputed attacks
  Checksum (SHA-256) | Accidental corruption, tampering in transit
  HMAC               | Message forgery, man-in-the-middle attacks

  GOLDEN RULES:
    1. Never store a plain-text password.
    2. Always use a unique random salt per user.
    3. Publish checksums alongside any file you distribute.
    4. Use HMAC (not bare hashing) when authenticating messages.
""")


if __name__ == "__main__":
    main()
