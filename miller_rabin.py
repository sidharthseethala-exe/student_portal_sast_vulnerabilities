import secrets
import time
from sympy import isprime

# Miller-Rabin Primality Test
def miller_rabin(n, k=20):

    if n < 2:
        return False

    if n == 2 or n == 3:
        return True

    if n % 2 == 0:
        return False

    # Write n-1 as 2^r * d
    d = n - 1
    r = 0

    while d % 2 == 0:
        d //= 2
        r += 1

    # Perform k rounds
    for _ in range(k):

        a = secrets.randbelow(n - 3) + 2

        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(r - 1):
            x = pow(x, 2, n)

            if x == n - 1:
                break
        else:
            return False

    return True


# Prime Generation
def generate_prime(bits=512):

    candidates_tested = 0
    rounds = 20

    start_time = time.time()

    while True:

        # Generate random 512-bit odd candidate
        candidate = secrets.randbits(bits)

        candidate |= (1 << (bits - 1))
        candidate |= 1

        candidates_tested += 1

        if miller_rabin(candidate, rounds):

            end_time = time.time()
            execution_time = end_time - start_time

            return candidate, candidates_tested, rounds, execution_time


# Main Program
prime, count, rounds, execution_time = generate_prime(512)

print("\n========== PRIME GENERATION RESULTS ==========")

print("\nGenerated Prime Candidate:")
print(prime)

print("\nActual Bit Length:", prime.bit_length())

print("Number of Candidates Tested:", count)

print("Number of Miller-Rabin Rounds:", rounds)

print("Total Execution Time:", execution_time, "seconds")


# Verification 1: Bit Length
print("\n========== VERIFICATION ==========")

if prime.bit_length() == 512:
    print("Bit Length Verification: PASSED")
else:
    print("Bit Length Verification: FAILED")


# Verification 2: Miller-Rabin
if miller_rabin(prime, rounds):
    print("Miller-Rabin Verification: PASSED")
else:
    print("Miller-Rabin Verification: FAILED")


# Verification 3: Independent SymPy Verification
if isprime(prime):
    print("Independent SymPy Verification: PASSED")
else:
    print("Independent SymPy Verification: FAILED")
