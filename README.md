
# Public Key Cryptography

## Project Overview

This project demonstrates the mathematical foundations of 
public key cryptography using Python. It includes the manual
implementation of mathematical algorithms, the RSA 
cryptosystem, and the Chinese Remainder Theorem (CRT).

The project was developed as an academic assignment to 
understand how cryptographic algorithms work internally 
without relying on external mathematical libraries.

## Objectives

- Understand the mathematical foundations of cryptography.
- Implement the Extended Euclidean Algorithm from scratch.
- Implement efficient modular exponentiation.
- Generate RSA public and private keys.
- Perform RSA encryption and decryption.
- Solve multiple congruences using CRT.

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub
- Markdown

No external Python libraries are required.

## Project Implementation

### Part 1: Mathematical Toolkit

File: `mathematical_toolkit.py`

This part implements two important mathematical algorithms:

- Extended Euclidean Algorithm (EEA): Calculates the 
  modular multiplicative inverse by tracking quotients,
  remainders, and coefficients.

- Fast Modular Exponentiation: Uses the Square-and-Multiply
  algorithm to calculate modular powers efficiently.

The Square-and-Multiply algorithm requires O(log B) modular
arithmetic operations, where B is the exponent.

### Part 2: RSA Cryptosystem

File: `rsa.py`

This part implements a complete educational RSA system,
including key generation, encryption, and decryption.

The mathematical functions developed in Part 1 are reused
to calculate the private key and perform encryption and
decryption.

#### RSA Test Results

| Parameter | Value |
|---|---:|
| First Prime (p) | 17 |
| Second Prime (q) | 23 |
| Public Exponent (e) | 27 |
| Modulus (n) | 391 |
| Euler's Totient | 352 |
| Private Exponent (d) | 339 |
| Original Plaintext | 42 |
| Ciphertext | 172 |
| Decrypted Plaintext | 42 |

The decrypted plaintext matches the original message,
confirming successful encryption and decryption for the
given test case.

### Part 3: Chinese Remainder Theorem

File: `crt.py`

The CRT solver calculates the smallest positive integer
that satisfies a system of modular equations.

Given equations:

- X mod 3 = 2
- X mod 5 = 3
- X mod 7 = 2

Global modulus: 105

Final solution: X = 23

The calculated solution satisfies all three equations.

## Project Structure

```text
Public_Key_Cryptography/
├── mathematical_toolkit.py
├── rsa.py
├── crt.py
├── Screenshots/
│   ├── Part1_Mathematical_Toolkit.png
│   ├── Part2_RSA_Output.png
│   └── Part3_CRT_Output.png
├── Technical_Report.pdf
├── README.md
└── .gitignore
```

## How to Run

Make sure Python 3 is installed on your system.

Run the following commands from the project directory.

### Part 1: Mathematical Toolkit

```bash
python mathematical_toolkit.py
```

### Part 2: RSA Cryptosystem

```bash
python rsa.py
```

### Part 3: CRT Solver

```bash
python crt.py
```

## Execution Screenshots

### Mathematical Toolkit

![Mathematical Toolkit](Screenshots/Part1_Mathematical_Toolkit.png)

### RSA Cryptosystem

![RSA Output](Screenshots/Part2_RSA_Output.png)

### CRT Solver

![CRT Output](Screenshots/Part3_CRT_Output.png)

## Technical Report

The technical report explains the mathematical algorithms,
their working, time complexity, and the step-by-step
calculation of the RSA private key.

[View Technical Report](Technical_Report.pdf)

## Learning Outcomes

Through this project, I learned:

- How modular arithmetic is used in cryptography.
- How the Extended Euclidean Algorithm calculates inverses.
- How Square-and-Multiply improves computational efficiency.
- How RSA generates keys and encrypts and decrypts messages.
- How CRT solves multiple modular equations.
- How to organize and document a Python project using GitHub.

## Purpose of the Repository

This repository was created to document my practical 
understanding of public key cryptography, maintain the 
project source code, and share an educational implementation
of mathematical and cryptographic algorithms.

It also serves as part of my technical portfolio and allows
others to understand and reproduce the implementation.

## Disclaimer

This project is developed for academic and educational
purposes only. It uses small prime numbers and textbook RSA
without secure padding and is not intended for real-world
security applications.
