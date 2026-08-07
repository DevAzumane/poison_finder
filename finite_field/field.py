# finite_field/field.py

class FiniteField:
    """
    Generic finite field GF(2^m)

    Supports:
        GF(4)
        GF(8)
        GF(16)
        GF(32)
        GF(64)
        GF(128)
        GF(256)
    """

    PRIMITIVES = {
        2: 0b111,        # x² + x + 1
        3: 0b1011,       # x³ + x + 1
        4: 0b10011,      # x⁴ + x + 1
        5: 0b100101,     # x⁵ + x² + 1
        6: 0b1000011,    # x⁶ + x + 1
        7: 0b10001001,   # x⁷ + x³ + 1
        8: 0x11D         # x⁸+x⁴+x³+x²+1
    }


    def __init__(self, m):

        if m not in self.PRIMITIVES:
            raise ValueError(
                f"GF(2^{m}) not supported"
            )


        self.m = m

        self.field_size = 1 << m

        self.primitive = self.PRIMITIVES[m]


        # log table size = field elements
        self.log_table = [
            0
        ] * self.field_size


        # exponent table needs duplication
        self.exp_table = [
            0
        ] * (
            2 * (self.field_size - 1)
        )


        self._generate_tables()



    def __repr__(self):

        return (
            f"GF(2^{self.m})"
        )



    def _generate_tables(self):

        value = 1


        for exponent in range(
            self.field_size - 1
        ):

            self.exp_table[
                exponent
            ] = value


            self.log_table[
                value
            ] = exponent


            value <<= 1


            # polynomial reduction
            if value & self.field_size:

                value ^= self.primitive



        # duplicate table
        for i in range(
            self.field_size - 1,
            2 * (self.field_size - 1)
        ):

            self.exp_table[i] = (
                self.exp_table[
                    i - (self.field_size - 1)
                ]
            )



    def _validate(self, value):

        if value < 0 or value >= self.field_size:

            raise ValueError(
                f"{value} is not valid in {self}"
            )



    def add(self, a, b):

        self._validate(a)
        self._validate(b)

        return a ^ b



    def subtract(self, a, b):

        self._validate(a)
        self._validate(b)

        return a ^ b



    def multiply(self, a, b):

        self._validate(a)
        self._validate(b)


        if a == 0 or b == 0:

            return 0


        exponent = (
            self.log_table[a]
            +
            self.log_table[b]
        )


        return self.exp_table[
            exponent
        ]



    def divide(self, a, b):

        self._validate(a)
        self._validate(b)


        if b == 0:

            raise ZeroDivisionError(
                "Division by zero"
            )


        if a == 0:

            return 0


        exponent = (
            self.log_table[a]
            -
            self.log_table[b]
        )


        exponent %= (
            self.field_size - 1
        )


        return self.exp_table[
            exponent
        ]



    def inverse(self, a):

        self._validate(a)


        if a == 0:

            raise ZeroDivisionError(
                "Zero has no inverse"
            )


        return self.exp_table[
            (
                self.field_size - 1
                -
                self.log_table[a]
            )
            %
            (
                self.field_size - 1
            )
        ]



    def power(self, a, exponent):

        self._validate(a)


        if exponent == 0:

            return 1


        if a == 0:

            return 0


        value = (
            self.log_table[a]
            *
            exponent
        )


        value %= (
            self.field_size - 1
        )


        return self.exp_table[
            value
        ]



    @property
    def zero(self):

        return 0



    @property
    def one(self):

        return 1