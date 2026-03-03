"""
=============================================================
  INTRODUCTION TO BLOCKCHAIN TECHNOLOGY
  A Simple Python Demonstration for Lectures
=============================================================

CORE CONCEPTS COVERED:
  1. What is a Block?
  2. What is Hashing?
  3. How blocks are chained (the "chain" in blockchain)
  4. Tamper detection (immutability)
  5. Simple Proof-of-Work (Mining)
"""

import hashlib
import json
import time


# ---------------------------------------------
# CONCEPT 1: Hashing
# ---------------------------------------------
# A hash function takes ANY input and produces a fixed-length
# "fingerprint". The same input ALWAYS gives the same output,
# but changing even ONE character gives a completely different hash.

def demonstrate_hashing():
    print("=" * 60)
    print("CONCEPT 1: HASHING")
    print("=" * 60)

    messages = [
        "Hello, World!",
        "Hello, world!",   # lowercase 'w' - completely different hash!
        "Blockchain is fun",
    ]

    for msg in messages:
        digest = hashlib.sha256(msg.encode()).hexdigest()
        print(f"  Input : {msg!r}")
        print(f"  SHA256: {digest}")
        print()


# ---------------------------------------------
# CONCEPT 2: The Block
# ---------------------------------------------
# Each block stores:
#  - index        - its position in the chain
#  - timestamp    - when it was created
#  - data         - the payload (e.g. transactions)
#  - previous_hash- the hash of the block before it  &lt;-- THE KEY IDEA
#  - nonce        - a number used in Proof-of-Work
#  - hash         - this block's own fingerprint

class Block:
    def __init__(self, index, data, previous_hash="0" * 64):
        self.index         = index
        self.timestamp     = time.strftime("%Y-%m-%d %H:%M:%S")
        self.data          = data
        self.previous_hash = previous_hash
        self.nonce         = 0
        self.hash          = self.calculate_hash()

    def calculate_hash(self):
        """Produce a SHA-256 fingerprint of this block's contents."""
        block_string = json.dumps({
            "index":         self.index,
            "timestamp":     self.timestamp,
            "data":          self.data,
            "previous_hash": self.previous_hash,
            "nonce":         self.nonce,
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine(self, difficulty=3):
        """
        CONCEPT 5: Proof-of-Work
        Keep incrementing nonce until the hash starts with
        `difficulty` leading zeros.  This makes forging blocks
        computationally expensive.
        """
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()

    def __repr__(self):
        label = "(Genesis)" if self.index == 0 else ""
        return (
            f"\n  +-- Block #{self.index} {label}\n"
            f"  |   Timestamp    : {self.timestamp}\n"
            f"  |   Data         : {self.data}\n"
            f"  |   Nonce        : {self.nonce}\n"
            f"  |   Prev Hash    : {self.previous_hash[:20]}...\n"
            f"  +-> This Hash    : {self.hash[:20]}...\n"
        )


# ---------------------------------------------
# CONCEPT 3 & 4: The Blockchain
# ---------------------------------------------
class Blockchain:
    DIFFICULTY = 3   # number of leading zeros required

    def __init__(self):
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        """The very first block - it has no predecessor."""
        genesis = Block(0, "Genesis Block - the beginning of the chain")
        genesis.mine(self.DIFFICULTY)
        return genesis

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        """Add a new block, linking it to the previous one."""
        new_block = Block(
            index         = len(self.chain),
            data          = data,
            previous_hash = self.get_latest_block().hash,  # &lt;-- the chain link
        )
        print(f"  [Mining] Block #{new_block.index}...", end=" ", flush=True)
        new_block.mine(self.DIFFICULTY)
        self.chain.append(new_block)
        print(f"done!  (nonce={new_block.nonce})")

    # -- CONCEPT 4: Tamper Detection --------------------------------------
    def is_valid(self):
        """
        Walk the chain and verify two things per block:
          1. Its stored hash still matches its current contents.
          2. Its previous_hash matches the actual hash of the block before it.
        If anyone edits a block, BOTH checks fail for every block after it.
        """
        for i in range(1, len(self.chain)):
            current  = self.chain[i]
            previous = self.chain[i - 1]

            # Has the block been tampered with?
            if current.hash != current.calculate_hash():
                return False, f"Block #{i} has been TAMPERED - hash mismatch!"

            # Is the chain link intact?
            if current.previous_hash != previous.hash:
                return False, f"Block #{i} is BROKEN - previous_hash doesn't match!"

        return True, "Chain is VALID [OK]"


# ---------------------------------------------
# MAIN DEMO
# ---------------------------------------------
def main():
    # -- Step 1: Hashing --------------------------------------------------
    demonstrate_hashing()

    # -- Step 2: Build a blockchain ---------------------------------------
    print("=" * 60)
    print("CONCEPT 2-3: BUILDING THE BLOCKCHAIN")
    print("=" * 60)

    bc = Blockchain()
    bc.add_block({"from": "Alice", "to": "Bob",     "amount": 50})
    bc.add_block({"from": "Bob",   "to": "Charlie", "amount": 25})
    bc.add_block({"from": "Alice", "to": "Charlie", "amount": 10})

    print("\nBlockchain contents:")
    for block in bc.chain:
        print(block)

    # -- Step 3: Validate the chain ---------------------------------------
    print("=" * 60)
    print("CONCEPT 4: TAMPER DETECTION")
    print("=" * 60)

    valid, msg = bc.is_valid()
    print(f"\n[Before tampering]  {msg}")

    # Someone tries to alter Block #1
    print("\n  >> Attacker silently edits Block #1 data...")
    bc.chain[1].data = {"from": "Alice", "to": "Bob", "amount": 9999}

    valid, msg = bc.is_valid()
    print(f"\n[After  tampering]  {msg}")

    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS")
    print("=" * 60)
    print("""
  1. HASHING    - Every block has a unique fingerprint.
  2. LINKING    - Each block stores the previous block's hash,
                  creating an unbreakable chain.
  3. IMMUTABILITY - Editing any block breaks all hashes that follow.
  4. PROOF-OF-WORK - Making new blocks hard to compute prevents spam
                  and makes rewriting history prohibitively expensive.
  5. DECENTRALISATION (not shown here) - In a real network, thousands
                  of nodes each hold a copy; consensus rules decide
                  which chain is "truth".
""")


if __name__ == "__main__":
    main()
