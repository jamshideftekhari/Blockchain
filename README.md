# Introduction to Blockchain Technology
### A Beginner-Friendly Python Demonstration

---

## Instructor Information

| Field        | Details                          |
|--------------|----------------------------------|
| **Name**     | [Your Name]                      |
| **Institution** | [University / College / Department] |
| **Course**   | [Course Code] - [Course Name]    |
| **Topic**    | Blockchain Technology - Lecture Demo |
| **Contact**  | [your.email@institution.edu]     |
| **Date**     | March 2026                       |

> Fill in the fields above before distributing this material to students.

---

## Overview

This repository contains a single self-contained Python script that introduces
the core ideas behind blockchain technology - no third-party libraries required.

It is designed to be run **live during a lecture** so students can see the output
step by step as each concept is explained.

---

## Learning Objectives

By the end of this demo, students will be able to:

1. Explain what a **cryptographic hash** is and why it is useful.
2. Describe the structure of a **block** and what data it holds.
3. Explain how blocks are **linked** into a chain using hashes.
4. Demonstrate how the chain **detects tampering** automatically.
5. Describe the purpose of **Proof-of-Work** and what "mining" means.

---

## Prerequisites

- Python 3.x installed (no additional packages needed)
- Basic familiarity with Python (variables, functions, classes)
- No prior knowledge of blockchain or cryptography is assumed

---

## File Structure

```
Blockchain/
    blockchain_demo.py        - Blockchain concepts (hashing, chaining, mining, tamper detection)
    hashing_security_demo.py  - Real-world data security using hashing
    README.md                 - This file
```

---

## How to Run

Open a terminal in this folder and run either script:

```bash
py blockchain_demo.py
py hashing_security_demo.py
```

Or, depending on your Python installation:

```bash
python blockchain_demo.py
python3 hashing_security_demo.py
```

`blockchain_demo.py` runs automatically from start to finish.
`hashing_security_demo.py` pauses between each scenario - press **Enter** to advance.
This is intentional for live lecture delivery.

Expected runtime: a few seconds per script (the mining loop adds a short delay by design).

---

## Demo Walkthrough

The script is divided into clearly labelled sections that match the lecture flow.

### Section 1 - Hashing

Shows how SHA-256 produces a fixed-length fingerprint for any input.
The key point: changing even **one character** produces a completely different hash.

```
Input : 'Hello, World!'
SHA256: dffd6021bb2bd5b0af676290809ec3a53191dd81c7f70a4b28688a362182986f

Input : 'Hello, world!'   <-- only 'w' changed
SHA256: 315f5bdb76d078c43b8ac0064e4a0164612b1fce77c869345bfc94c75894edd3
```

### Section 2 - Building the Chain

Creates a blockchain with a Genesis block followed by three transaction blocks.
Each block displays its `Prev Hash` (the previous block's hash) and its own hash,
showing how the chain is formed link by link.

### Section 3 - Tamper Detection

An "attacker" modifies the data in Block 1.
The validator immediately catches it because the stored hash no longer matches
the block's actual contents.

```
[Before tampering]  Chain is VALID [OK]
[After  tampering]  Block #1 has been TAMPERED - hash mismatch!
```

---

## Concept Summary Table

| Concept           | What it means in plain English                                      |
|-------------------|----------------------------------------------------------------------|
| Hash              | A unique fingerprint of data - any change breaks it completely       |
| Block             | A container holding data, a timestamp, and the previous block's hash |
| Chain             | Blocks linked by storing each other's hashes                        |
| Immutability      | Editing any block invalidates all blocks that follow it             |
| Proof-of-Work     | A puzzle (find the right nonce) that makes forging blocks expensive |
| Decentralisation  | Thousands of nodes each hold a copy - no single point of control    |

---

## Suggested Lecture Talking Points

1. **Before running** - Ask students: "How would you prove that a document
   hasn't been changed since you wrote it?" Lead into hashing.

2. **After the hashing section** - Point out that Bitcoin uses SHA-256 for
   exactly this reason. Two different inputs **never** produce the same hash
   (collision resistance).

3. **After building the chain** - Walk through the printed output and show
   that `Prev Hash` in Block 2 is identical to `This Hash` in Block 1.
   This is the "chain" in blockchain.

4. **After tampering** - Ask: "If this were a decentralised network with
   1,000 nodes, what would happen when one node tried to broadcast its
   tampered chain?" (Answer: the other 999 nodes would reject it because
   their chains would not match.)

5. **Proof-of-Work discussion** - Change `DIFFICULTY = 3` to `DIFFICULTY = 5`
   in the `Blockchain` class and rerun. Students will notice mining takes
   noticeably longer - this illustrates why attacking Bitcoin's history is
   impractical.

---

## Possible Student Exercises

| Exercise | Description |
|----------|-------------|
| Easy     | Change the `data` in a block and observe the tamper detection |
| Easy     | Hash your own name and compare it with a classmate's |
| Medium   | Increase `DIFFICULTY` and measure how the nonce count grows |
| Medium   | Add a fourth transaction block to the chain |
| Hard     | After tampering with a block, try to re-mine it and all blocks after it to "fix" the chain |
| Hard     | Add a simple peer network simulation with two `Blockchain` instances and a consensus check |

---

---

## Script 2 - Securing Data with Hashing (`hashing_security_demo.py`)

This second script focuses on **real-world security applications** of hashing.
It progresses through five scenarios in a logical "wrong to right" order.

### Scenario 1 - Plain-text Password Storage
Shows a simulated database with passwords stored as-is.
Ask students: *"What happens if this file leaks?"*

### Scenario 2 - Basic Hashing
Passwords are hashed before storage. Demonstrates login verification.
Introduces the weakness: the hash of `"password"` is always the same -
attackers use precomputed **rainbow tables** to reverse it instantly.

### Scenario 3 - Salted Hashing (industry standard)
A random **salt** is generated per user and combined with the password
before hashing. Even users with identical passwords get different hashes.
Rainbow tables become useless.

```
alice    salt=6536f2...    hash=16c916...
bob      salt=f51651...    hash=a7b59b...
carol    salt=40827...     hash=2a1244...
```
All three have the same password `"password"` - hashes are completely different.

### Scenario 4 - File Integrity (Checksums)
Simulates publishing a file with a SHA-256 checksum.
Changing `500` to `5000` in the content produces an entirely different hash,
immediately exposing tampering.

### Scenario 5 - HMAC (Message Authentication)
An API-style scenario where Alice signs a message with a shared secret key.
An attacker who changes the amount from 100 to 9999 cannot forge a valid
HMAC without the secret key - the server rejects the message.

### Summary Table (printed at the end)

```
Technique          | Protects Against
-------------------+------------------------------------------
Plain-text         | Nothing - do NOT use
Basic hashing      | Casual snooping, but not rainbow tables
Salted hashing     | Rainbow tables, precomputed attacks
Checksum (SHA-256) | Accidental corruption, tampering in transit
HMAC               | Message forgery, man-in-the-middle attacks
```

---

## Key Limitations of This Demo

This is a simplified model for teaching purposes. Real blockchain systems also include:

- **Decentralised peer-to-peer networking** - thousands of independent nodes
- **Digital signatures** - cryptographic proof that transactions are authorised
- **Merkle trees** - efficient hashing of many transactions into one root hash
- **Consensus algorithms** - how nodes agree on the "true" chain (e.g. Nakamoto consensus)
- **Smart contracts** - self-executing code stored on the chain (e.g. Ethereum)

---

## License

This material is provided for educational use.
You are free to use, adapt, and share it for non-commercial teaching purposes
with attribution to the original author.

---

*Generated as a teaching aid for introductory blockchain lectures.*
