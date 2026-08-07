from matrix.rs_matrix_generator import RSMatrixGenerator
from kautz_singleton.fast_verifier import FastDisjunctnessVerifier
from kautz_singleton.cp_sat_verifier import CPSATDisjunctnessVerifier

BOTTLES = 1000

candidate = {
    "field_type": "prime",
    "field_size": 11,
    "message_length": 3,
    "codeword_length": 7,
    "distance": 5,
    "tests": 77
}


print("=" * 70)
print("FINAL OPTIMIZED 77 × 1000 VALIDATION")
print("=" * 70)


# ============================================================
# GENERATE MATRIX
# ============================================================

generator = RSMatrixGenerator(
    items=BOTTLES,
    candidate=candidate
)

matrix = generator.generate()

print()
print(
    "Matrix shape:",
    matrix.shape
)


# ============================================================
# EXACT FAST VERIFICATION
# ============================================================

checker = FastDisjunctnessVerifier(
    matrix,
    defectives=3
)

result = checker.verify_exact()


# ============================================================
# FINAL RESULT
# ============================================================

print()
print("=" * 70)
print("FINAL RESULT")
print("=" * 70)

if result:

    print(
        "✅ 77 × 1000 MATRIX IS EXACTLY 3-DISJUNCT"
    )

else:

    print(
        "❌ 77 × 1000 MATRIX IS NOT 3-DISJUNCT"
    )


# from kautz_singleton.verifier import CPSATDisjunctnessVerifier


print("=" * 70)
print("FINAL MATRIX CERTIFICATION")
print("=" * 70)

print()
print("Expected matrix : 77 × 1000")
print("Expected d      : 3")
print()


checker = CPSATDisjunctnessVerifier(
    matrix,
    defectives=3,
    time_limit=None
)


result = checker.verify()


print()
print("=" * 70)
print("FINAL CP-SAT RESULT")
print("=" * 70)

print(result)    