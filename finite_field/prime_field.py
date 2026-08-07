class PrimeField:

    def __init__(self, p):

        if not self._is_prime(p):
            raise ValueError(
                f"{p} is not prime"
            )

        self.p = p
        self.field_size = p
        self.size = p


    def __repr__(self):

        return f"GF({self.p})"


    def _validate(self, a):

        if a < 0 or a >= self.p:
            raise ValueError(
                f"{a} invalid in GF({self.p})"
            )


    def add(self, a, b):

        self._validate(a)
        self._validate(b)

        return (
            a + b
        ) % self.p


    def subtract(self, a, b):

        self._validate(a)
        self._validate(b)

        return (
            a - b
        ) % self.p


    def multiply(self, a, b):

        self._validate(a)
        self._validate(b)

        return (
            a * b
        ) % self.p


    def inverse(self, a):

        self._validate(a)

        if a == 0:
            raise ZeroDivisionError()

        return pow(
            a,
            self.p - 2,
            self.p
        )


    def divide(self, a, b):

        return self.multiply(
            a,
            self.inverse(b)
        )


    def power(self, a, exponent):

        self._validate(a)

        return pow(
            a,
            exponent,
            self.p
        )


    @property
    def zero(self):

        return 0


    @property
    def one(self):

        return 1


    @staticmethod
    def _is_prime(n):

        if n < 2:
            return False

        for i in range(
            2,
            int(n**0.5)+1
        ):

            if n % i == 0:
                return False

        return True