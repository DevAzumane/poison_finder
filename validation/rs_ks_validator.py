class RSKSValidator:
    """
    Validates the Reed-Solomon + Kautz-Singleton
    construction mathematically.

    For t defectives, the KS condition is:

        d > n * (t - 1) / t

    where:

        d = n - k + 1
    """

    def __init__(
        self,
        items,
        defectives,
        field_size,
        message_length,
        codeword_length
    ):

        self.items = items
        self.t = defectives
        self.q = field_size
        self.k = message_length
        self.n = codeword_length


    def capacity(self):

        return self.q ** self.k


    def distance(self):

        return (
            self.n
            - self.k
            + 1
        )


    def ks_threshold(self):

        return (
            self.n
            * (self.t - 1)
            / self.t
        )


    def capacity_valid(self):

        return (
            self.capacity()
            >= self.items
        )


    def distance_valid(self):

        return (
            self.distance()
            >
            self.ks_threshold()
        )


    def validate(self):

        capacity_ok = (
            self.capacity_valid()
        )

        distance_ok = (
            self.distance_valid()
        )

        return (
            capacity_ok
            and
            distance_ok
        )


    def report(self):

        d = self.distance()

        threshold = self.ks_threshold()

        print("=" * 70)
        print("RS + KAUTZ-SINGLETON VALIDATION")
        print("=" * 70)

        print(
            "Items              :",
            self.items
        )

        print(
            "Defectives         :",
            self.t
        )

        print(
            "Field size q       :",
            self.q
        )

        print(
            "Message length k   :",
            self.k
        )

        print(
            "Codeword length n  :",
            self.n
        )

        print(
            "Capacity q^k       :",
            self.capacity()
        )

        print(
            "Required capacity  :",
            self.items
        )

        print(
            "Minimum distance d :",
            d
        )

        print(
            "KS threshold       :",
            threshold
        )

        print(
            "Capacity valid     :",
            self.capacity_valid()
        )

        print(
            "KS condition valid :",
            self.distance_valid()
        )

        print("=" * 70)

        if self.validate():

            print(
                "✅ RS-KS construction is "
                f"{self.t}-disjunct"
            )

        else:

            print(
                "❌ RS-KS construction "
                "does not satisfy the condition"
            )

        print("=" * 70)