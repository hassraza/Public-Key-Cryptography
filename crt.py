
# Public Key Cryptography
# Part 3: Chinese Remainder Theorem

from mathematical_toolkit import calculate_inverse
from rsa import gcd


# Chinese Remainder Theorem Solver
def solve_crt(a_list, m_list):

    # Validate input lists
    if len(a_list) != len(m_list) or not a_list:
        raise ValueError("Lists must be non-empty and of equal length.")

    # Validate moduli
    for m in m_list:
        if m <= 1:
            raise ValueError("Moduli must be greater than 1.")

    # Check whether moduli are pairwise coprime
    for i in range(len(m_list)):
        for j in range(i + 1, len(m_list)):
            if gcd(m_list[i], m_list[j]) != 1:
                raise ValueError("Moduli must be pairwise coprime.")

    # Calculate global modulus M
    M = 1

    for m in m_list:
        M = M * m

    print("\nGlobal Modulus M:", M)

    total = 0

    # Calculate partial moduli and inverses
    for i in range(len(a_list)):

        a = a_list[i]
        m = m_list[i]

        Mi = M // m

        # Calculate inverse using EEA
        inverse = calculate_inverse(Mi, m)

        # Calculate individual contribution
        term = a * Mi * inverse

        total += term

        print("\nEquation", i + 1)
        print("Remainder:", a)
        print("Modulus:", m)
        print("Partial Modulus Mi:", Mi)
        print("Multiplicative Inverse:", inverse)
        print("Contribution:", term)

    # Calculate final solution
    X = total % M

    # Return smallest positive solution
    if X == 0:
        X = M

    print("\nSum of Contributions:", total)

    return X


# Testing CRT with assignment data
if __name__ == "__main__":

    a_list = [2, 3, 2]
    m_list = [3, 5, 7]

    print("=" * 45)
    print("PART 3: CHINESE REMAINDER THEOREM")
    print("=" * 45)

    print("\nRemainders:", a_list)
    print("Moduli:", m_list)

    # Solve CRT
    X = solve_crt(a_list, m_list)

    print("\nFinal Solution")
    print("Smallest Positive X:", X)

    # Verify all equations
    print("\nVerification")

    for a, m in zip(a_list, m_list):
        print(f"{X} mod {m} = {X % m}")

    if all(X % m == a % m for a, m in zip(a_list, m_list)):
        print("\nSUCCESS: All equations are satisfied!")
    else:
        print("\nFAILED: Verification unsuccessful.")
