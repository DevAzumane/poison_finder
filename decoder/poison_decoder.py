class PoisonDecoder:
    """
    Decodes defective/poisonous items from
    binary group-testing results.

    Uses the standard COMP-style decoding rule:

    If a test is negative, every item participating
    in that test is guaranteed to be non-defective.

    Therefore, an item is defective candidate only if
    it does NOT appear in any negative test.
    """

    def __init__(self, matrix):
        self.matrix = matrix

        self.rows, self.columns = (
            matrix.shape()
        )

    def decode(self, results, defectives=None):
        """
        Decode defective items.

        Parameters
        ----------
        results : list
            Test outcomes.
            0 = negative
            1 = positive

        defectives : int, optional
            Expected number of defective items.

        Returns
        -------
        list
            Decoded defective column indices.
        """

        if len(results) != self.rows:
            raise ValueError(
                "Result length does not match matrix rows"
            )

        # Initially every bottle is a candidate.
        candidates = set(
            range(self.columns)
        )

        # Negative test eliminates every bottle
        # participating in that test.
        for row in range(self.rows):

            if results[row] != 0:
                continue

            for column in list(candidates):

                if self.matrix.get(
                    row,
                    column
                ) == 1:

                    candidates.remove(column)

        decoded = sorted(candidates)

        # Optional consistency check.
        if (
            defectives is not None
            and len(decoded) != defectives
        ):
            raise ValueError(
                f"Decoder found {len(decoded)} candidates, "
                f"expected {defectives}"
            )

        return decoded