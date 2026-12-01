
# Public Key Cryptography
# Part 2: RSA Cryptosystem

from mathematical_toolkit import calculate_inverse, mod_exp


# Check whether a number is prime
def is_prime(num):
    if num < 2:
        return False

    i = 2
    while i * i <= num:
        if num % i == 0:
            return False
        i += 1

    return True


# Calculate GCD using Euclidean Algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return a


# RSA Key Generation
def generate_keys(p, q, e):

    # Validate prime numbers
    if not is_prime(p) or not is_prime(q) or p == q:
        raise ValueError("p and q must be distinct prime numbers.")

    # Calculate modulus and Euler's Totient
    n = p * q
    phi = (p - 1) * (q - 1)

    # Validate public exponent
    if not 1 < e < phi or gcd(e, phi) != 1:
        raise ValueError("Invalid public exponent.")

    # Calculate private exponent using EEA
    d = calculate_inverse(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key, phi


# RSA Encryption
def encrypt(M, public_key):
    e, n = public_key

    if not 0 <= M < n:
        raise ValueError("Plaintext must be between 0 and n-1.")

    return mod_exp(M, e, n)


# RSA Decryption
def decrypt(CT, private_key):
    d, n = private_key

    if not 0 <= CT < n:
        raise ValueError("Invalid ciphertext.")

    return mod_exp(CT, d, n)


# Testing RSA with assignment data
if __name__ == "__main__":

    p = 17
    q = 23
    e = 27
    M = 42

    print("=" * 45)
    print("PART 2: RSA CRYPTOSYSTEM")
    print("=" * 45)

    print("\nInput Parameters")
    print("Prime p:", p)
    print("Prime q:", q)
    print("Public Exponent e:", e)
    print("Original Plaintext M:", M)

    # Generate keys
    public_key, private_key, phi = generate_keys(p, q, e)

    print("\nKey Generation")
    print("Modulus n:", public_key[1])
    print("Euler's Totient Phi(n):", phi)
    print("GCD(e, Phi):", gcd(e, phi))
    print("Private Exponent d:", private_key[0])
    print("Public Key:", public_key)
    print("Private Key:", private_key)

    # Encrypt plaintext
    CT = encrypt(M, public_key)

    print("\nEncryption")
    print("Plaintext:", M)
    print("Ciphertext CT:", CT)

    # Decrypt ciphertext
    decrypted = decrypt(CT, private_key)

    print("\nDecryption")
    print("Ciphertext:", CT)
    print("Decrypted Plaintext:", decrypted)

    # Verify results
    print("\nVerification")

    if M == decrypted:
        print("SUCCESS: Original and decrypted messages match!")
    else:
        print("FAILED: Messages do not match.")
