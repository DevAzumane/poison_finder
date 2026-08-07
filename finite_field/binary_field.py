class BinaryField:
    """
    Finite Field GF(2^m)

    Elements are represented as integers.
    Example GF(16):

    0  -> 0000
    1  -> 0001
    x  -> 0010
    """

    def __init__(self, bits, primitive_polynomial):
        self.bits = bits
        self.size = 2 ** bits
        self.primitive_polynomial = primitive_polynomial

        self.mask = self.size - 1


    def add(self, a, b):
        """
        Addition in GF(2^m)
        = XOR
        """
        return a ^ b


    def subtract(self, a, b):
        """
        Same as addition in characteristic 2
        """
        return a ^ b


    def multiply(self, a, b):

        result = 0

        while b:

            if b & 1:
                result ^= a

            b >>= 1
            a <<= 1


            # reduction
            if a & self.size:
                a ^= self.primitive_polynomial


        return result & self.mask


    def power(self, a, n):

        result = 1

        while n:

            if n & 1:
                result = self.multiply(result, a)

            a = self.multiply(a, a)

            n >>= 1

        return result



    def inverse(self, a):

        if a == 0:
            raise ZeroDivisionError(
                "Zero has no inverse"
            )

        # Fermat:
        # a^(q-2)=a^-1

        return self.power(
            a,
            self.size - 2
        )



    def divide(self, a, b):

        return self.multiply(
            a,
            self.inverse(b)
        )



    def __repr__(self):

        return f"GF(2^{self.bits})"