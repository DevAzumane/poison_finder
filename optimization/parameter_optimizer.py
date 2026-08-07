class ParameterOptimizer:
    """
    Finds RS + Kautz-Singleton candidates.

    Objective:
        Minimize number of binary tests.

    For a q-ary Reed-Solomon code:

        Capacity:
            q^k >= number of items

        Minimum distance:
            d = n - k + 1

        Kautz-Singleton sufficient condition:
            d > n * (t - 1) / t

        Number of binary tests:
            q * n
    """

    PRIME_FIELDS = [
        5,
        7,
        11,
        13,
        17,
        19,
        23,
        29,
        31,
        37,
        41,
    ]

    BINARY_FIELDS = [
        {
            "field_type": "binary",
            "field_bits": 2,
            "field_size": 4,
        },
        {
            "field_type": "binary",
            "field_bits": 3,
            "field_size": 8,
        },
        {
            "field_type": "binary",
            "field_bits": 4,
            "field_size": 16,
        },
        {
            "field_type": "binary",
            "field_bits": 5,
            "field_size": 32,
        },
        {
            "field_type": "binary",
            "field_bits": 6,
            "field_size": 64,
        },
        {
            "field_type": "binary",
            "field_bits": 7,
            "field_size": 128,
        },
        {
            "field_type": "binary",
            "field_bits": 8,
            "field_size": 256,
        },
    ]


    def __init__(
        self,
        items,
        defectives,
        min_message_length=1
    ):

        self.items = items
        self.defectives = defectives
        self.min_message_length = (
            min_message_length
        )


    def capacity_ok(
        self,
        q,
        k
    ):
        """
        Every bottle must have
        a unique message.
        """

        return q ** k >= self.items


    def distance_ok(
        self,
        n,
        k
    ):
        """
        Kautz-Singleton condition:

            d > n(t-1)/t

        where:

            d = n-k+1
            t = number of defectives
        """

        distance = (
            n - k + 1
        )

        required = (
            n
            * (self.defectives - 1)
            / self.defectives
        )

        return distance > required


    def _add_candidates(
        self,
        candidates,
        field
    ):

        q = field["field_size"]


        # RS requires k <= n < q
        for k in range(
            self.min_message_length,
            q
        ):

            # Enough unique messages?
            if not self.capacity_ok(
                q,
                k
            ):
                continue


            for n in range(
                k + 1,
                q
            ):

                if not self.distance_ok(
                    n,
                    k
                ):
                    continue


                distance = (
                    n - k + 1
                )


                candidate = {
                    "field_type":
                        field["field_type"],

                    "field_size":
                        q,

                    "message_length":
                        k,

                    "codeword_length":
                        n,

                    "distance":
                        distance,

                    "tests":
                        q * n,
                }


                if "field_bits" in field:

                    candidate["field_bits"] = (
                        field["field_bits"]
                    )


                candidates.append(
                    candidate
                )


    def optimize(self):

        candidates = []


        # ====================================================
        # Binary extension fields
        # ====================================================

        for field in self.BINARY_FIELDS:

            self._add_candidates(
                candidates,
                field
            )


        # ====================================================
        # Prime fields
        # ====================================================

        for p in self.PRIME_FIELDS:

            field = {
                "field_type": "prime",
                "field_size": p,
            }

            self._add_candidates(
                candidates,
                field
            )


        # ====================================================
        # Sort
        # ====================================================

        candidates.sort(
            key=lambda x: (
                x["tests"],
                -x["distance"],
                x["field_size"],
                x["message_length"],
                x["codeword_length"],
            )
        )


        return candidates