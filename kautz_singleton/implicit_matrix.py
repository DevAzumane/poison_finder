class ImplicitMatrix:
    """
    Memory-efficient Kautz-Singleton matrix.

    Stores RS codewords instead of explicitly
    storing the complete binary matrix.
    """

    def __init__(
        self,
        codewords,
        field_size
    ):

        if not codewords:
            raise ValueError(
                "Codewords cannot be empty"
            )

        self.codewords = codewords
        self.q = field_size

        self.columns = len(codewords)

        self.positions = len(
            codewords[0]
        )

        self.rows = (
            self.positions * self.q
        )


    def shape(self):

        return (
            self.rows,
            self.columns
        )


    def get(
        self,
        row,
        column
    ):

        if row < 0 or row >= self.rows:
            raise IndexError(
                "Row out of range"
            )

        if column < 0 or column >= self.columns:
            raise IndexError(
                "Column out of range"
            )

        position = row // self.q
        symbol = row % self.q

        return int(
            self.codewords[column][position]
            == symbol
        )


    def column(
        self,
        column
    ):

        if column < 0 or column >= self.columns:
            raise IndexError(
                "Column out of range"
            )

        vector = [
            0
        ] * self.rows

        codeword = self.codewords[column]

        for position, symbol in enumerate(
            codeword
        ):

            row = (
                position * self.q
                + symbol
            )

            vector[row] = 1

        return vector