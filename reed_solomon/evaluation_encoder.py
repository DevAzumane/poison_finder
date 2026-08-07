class EvaluationEncoder:
    """
    Reed-Solomon evaluation encoder.

    Message:
        k coefficients

    Codeword:
        n evaluations
    """

    def __init__(
        self,
        message_length,
        codeword_length,
        field
    ):

        self.k = message_length
        self.n = codeword_length
        self.field = field

        if self.n >= self.field.field_size:
            raise ValueError(
                "Codeword length must be less than field size"
            )


    def encode(
        self,
        message
    ):

        if len(message) != self.k:
            raise ValueError(
                f"Expected message length {self.k}, "
                f"got {len(message)}"
            )

        codeword = []

        # Evaluate at 1,2,...,n
        for x in range(
            1,
            self.n + 1
        ):

            value = 0

            for coefficient in reversed(
                message
            ):

                value = self.field.multiply(
                    value,
                    x
                )

                value = self.field.add(
                    value,
                    coefficient
                )

            codeword.append(
                value
            )

        return codeword