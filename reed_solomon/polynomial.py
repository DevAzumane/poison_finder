class Polynomial:
    """
    Polynomial over a finite field.

    Representation:

    [a0, a1, a2 ...]

    means:

    a0 + a1*x + a2*x^2 + ...
    """

    def __init__(self, coefficients, field):

        self.field = field

        # remove unnecessary leading zeros
        while (
            len(coefficients) > 1
            and coefficients[-1] == 0
        ):
            coefficients.pop()

        self.coefficients = coefficients



    def degree(self):

        return len(self.coefficients) - 1



    def evaluate(self, x):

        result = 0


        # Horner's method

        for coeff in reversed(
            self.coefficients
        ):

            result = self.field.multiply(
                result,
                x
            )

            result = self.field.add(
                result,
                coeff
            )


        return result



    def add(self, other):

        max_len = max(
            len(self.coefficients),
            len(other.coefficients)
        )


        result = [0] * max_len


        for i in range(max_len):

            a = (
                self.coefficients[i]
                if i < len(self.coefficients)
                else 0
            )


            b = (
                other.coefficients[i]
                if i < len(other.coefficients)
                else 0
            )


            result[i] = self.field.add(
                a,
                b
            )


        return Polynomial(
            result,
            self.field
        )



    def multiply(self, other):

        result = [
            0
        ] * (
            self.degree()
            +
            other.degree()
            +
            1
        )


        for i,a in enumerate(
            self.coefficients
        ):

            for j,b in enumerate(
                other.coefficients
            ):

                product = self.field.multiply(
                    a,
                    b
                )


                result[i+j] = self.field.add(
                    result[i+j],
                    product
                )


        return Polynomial(
            result,
            self.field
        )


    def divide(self, divisor):
        """
        Polynomial long division.

        Returns ONLY the remainder.
        """

        dividend = self.coefficients[:]

        divisor_deg = divisor.degree()
        divisor_lead = divisor.coefficients[-1]

        while len(dividend) >= len(divisor.coefficients):

            coeff = self.field.divide(
                dividend[-1],
                divisor_lead
            )

            shift = (
                len(dividend)
                -
                len(divisor.coefficients)
            )

            for i in range(len(divisor.coefficients)):

                dividend[
                    shift + i
                ] = self.field.subtract(

                    dividend[
                        shift + i
                    ],

                    self.field.multiply(
                        coeff,
                        divisor.coefficients[i]
                    )
                )

            while (
                len(dividend) > 1
                and
                dividend[-1] == 0
            ):
                dividend.pop()

        return Polynomial(
            dividend,
            self.field
        )

    def scale(self, scalar):

        return Polynomial(
            [
                self.field.multiply(
                    scalar,
                    c
                )
                for c in self.coefficients
            ],
            self.field
        )



    def __repr__(self):

        return str(
            self.coefficients
        )