class KautzSingletonMapper:
    """
    Maps an RS codeword over GF(q)
    to a binary Kautz-Singleton identity.
    """

    def __init__(
        self,
        field_size
    ):

        if field_size <= 0:
            raise ValueError(
                "Field size must be positive"
            )

        self.q = field_size


    def symbol_to_row(
        self,
        position,
        symbol
    ):

        if position < 0:
            raise ValueError(
                "Position must be non-negative"
            )

        if symbol < 0 or symbol >= self.q:
            raise ValueError(
                "Invalid field symbol"
            )

        return (
            position * self.q
            + symbol
        )


    def codeword_to_identity(
        self,
        codeword
    ):

        rows = (
            len(codeword)
            * self.q
        )

        identity = [
            0
        ] * rows

        for position, symbol in enumerate(
            codeword
        ):

            row = self.symbol_to_row(
                position,
                symbol
            )

            identity[row] = 1

        return identity