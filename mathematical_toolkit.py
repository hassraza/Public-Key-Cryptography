# Public Key Cryptography
# Part 1: Mathematical Toolkit


def calculate_inverse(e, phi):
    if phi <= 1:
        raise ValueError("Modulus must be greater than 1.")

    r1, r2 = phi, e % phi
    t1, t2 = 0, 1

    while r2 != 0:
        quotient = r1 // r2

        r1, r2 = r2, r1 - quotient * r2
        t1, t2 = t2, t1 - quotient * t2

    # Check whether the inverse exists
    if r1 != 1:
        raise ValueError("Modular inverse does not exist.")

    return t1 % phi


def mod_exp(base, exp, mod):
    if mod <= 0 or exp < 0:
        raise ValueError("Invalid modulus or exponent.")

    result = 1 % mod
    base = base % mod

    while exp > 0:
        # Multiply when the exponent is odd
        if exp % 2 == 1:
            result = (result * base) % mod

        # Square the base
        base = (base * base) % mod

        # Divide the exponent by 2
        exp = exp // 2

    return result


if __name__ == "__main__":
    print("=" * 45)
    print("PART 1: MATHEMATICAL TOOLKIT")
    print("=" * 45)

    print("\nExtended Euclidean Algorithm")
    print("Number: 7")
    print("Modulus: 40")
    print("Modular Inverse:", calculate_inverse(7, 40))

    print("\nFast Modular Exponentiation")
    print("Base: 3")
    print("Exponent: 13")
    print("Modulus: 17")
    print("Result:", mod_exp(3, 13, 17))

    print("\nTesting Completed Successfully!")