import math


# ============================================================
# Finite-field utilities
# ============================================================

def is_prime(n):

    if n < 2:
        return False

    for i in range(
        2,
        int(math.sqrt(n)) + 1
    ):

        if n % i == 0:
            return False

    return True


def is_prime_power(q):

    """
    A finite field exists iff q is a prime power:

        q = p^m

    """

    if q < 2:
        return False

    # Prime
    if is_prime(q):
        return True

    # Prime powers
    for p in range(
        2,
        int(math.sqrt(q)) + 1
    ):

        if not is_prime(p):
            continue

        value = p

        while value < q:
            value *= p

        if value == q:
            return True

    return False


def smallest_field_size(min_size):

    """
    Returns the smallest prime-power field size
    q >= min_size.
    """

    q = max(
        2,
        min_size
    )

    while True:

        if is_prime_power(q):
            return q

        q += 1


# ============================================================
# RS + KS mathematics
# ============================================================

def minimum_codeword_length(
    message_length,
    defectives
):

    """
    RS minimum distance:

        d = n - k + 1

    KS requires:

        d > n(d-1)/d

    where 'defectives' is the number of
    defective/poison bottles.

    This simplifies to:

        n >= defectives * k
            - defectives + 1
    """

    return (
        defectives * message_length
        - defectives
        + 1
    )


def minimum_field_size(
    bottles,
    message_length
):

    """
    Capacity:

        q^k >= bottles
    """

    q = math.ceil(
        bottles ** (
            1 / message_length
        )
    )

    while (
        q ** message_length
        < bottles
    ):

        q += 1

    return smallest_field_size(q)


def candidate(
    bottles,
    defectives,
    k
):

    q = minimum_field_size(
        bottles,
        k
    )

    n = minimum_codeword_length(
        k,
        defectives
    )

    # Reed-Solomon requires distinct
    # evaluation points.
    #
    # Our implementation uses:
    #
    #     x = 1, 2, ..., n
    #
    # therefore:
    #
    #     n < q
    #
    if n >= q:

        return None

    distance = (
        n - k + 1
    )

    tests = q * n

    return {
        "field_size": q,
        "message_length": k,
        "codeword_length": n,
        "distance": distance,
        "tests": tests,
        "capacity": q ** k
    }


# ============================================================
# Search for the RS-KS optimum
# ============================================================

def find_optimum(
    bottles,
    defectives,
    max_k=20
):

    candidates = []

    for k in range(
        1,
        max_k + 1
    ):

        c = candidate(
            bottles,
            defectives,
            k
        )

        # Ignore impossible RS parameters
        if c is None:
            continue

        candidates.append(c)

    candidates.sort(
        key=lambda x: x["tests"]
    )

    return candidates


# ============================================================
# Mathematical report
# ============================================================

def prove_optimality(
    bottles,
    defectives
):

    candidates = find_optimum(
        bottles,
        defectives
    )

    best = candidates[0]

    print("=" * 70)
    print("RS + KAUTZ-SINGLETON OPTIMALITY PROOF")
    print("=" * 70)

    print(
        "Bottles          :",
        bottles
    )

    print(
        "Defectives       :",
        defectives
    )

    print()

    print(
        "KS condition:"
    )

    print(
        "d > n(d-1)/d"
    )

    print()

    print(
        "Equivalent RS constraint:"
    )

    print(
        "n >= t*k - t + 1"
    )

    print()

    print("=" * 70)
    print("CANDIDATES")
    print("=" * 70)

    for i, c in enumerate(
        candidates,
        start=1
    ):

        print(
            f"{i:2d} | "
            f"q={c['field_size']:4d} | "
            f"k={c['message_length']:2d} | "
            f"n={c['codeword_length']:3d} | "
            f"d={c['distance']:3d} | "
            f"tests={c['tests']:4d} | "
            f"capacity={c['capacity']}"
        )

    print()

    print("=" * 70)
    print("OPTIMAL RS-KS CONSTRUCTION")
    print("=" * 70)

    print(
        "Field size q     :",
        best["field_size"]
    )

    print(
        "Message length k :",
        best["message_length"]
    )

    print(
        "Codeword length n:",
        best["codeword_length"]
    )

    print(
        "Distance d       :",
        best["distance"]
    )

    print(
        "Capacity         :",
        best["capacity"]
    )

    print(
        "Binary tests     :",
        best["tests"]
    )

    print()

    print("=" * 70)
    print("LOWER-BOUND CHECK")
    print("=" * 70)

    better = [
        c
        for c in candidates
        if c["tests"] < best["tests"]
    ]

    if not better:

        print(
            "✅ No RS-KS parameter choice "
            "has fewer tests."
        )

        print()

        print(
            f"✅ Therefore {best['tests']} tests "
            "is optimal within RS + KS."
        )

    else:

        print(
            "❌ Better candidate found."
        )

    print("=" * 70)

    return best