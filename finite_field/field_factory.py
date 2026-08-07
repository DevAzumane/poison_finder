from .prime_field import PrimeField
from .binary_field import BinaryField


def create_field(candidate):

    field_type = candidate["field_type"]
    q = candidate["field_size"]

    if field_type == "prime":

        return PrimeField(q)

    if field_type == "binary":

        bits = candidate["field_bits"]

        primitive_polynomials = {
            2: 0b111,
            3: 0b1011,
            4: 0b10011,
            5: 0b100101,
            6: 0b1000011,
            7: 0b10001001,
            8: 0x11D,
        }

        if bits not in primitive_polynomials:
            raise ValueError(
                f"No primitive polynomial configured for GF(2^{bits})"
            )

        return BinaryField(
            bits,
            primitive_polynomials[bits]
        )

    raise ValueError(
        f"Unknown field type: {field_type}"
    )