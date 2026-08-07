import time


class FastDisjunctnessVerifier:
    """
    Exact and optimized d-disjunctness verifier.

    Uses:
        - Python integer bitsets for matrix columns
        - row -> candidate-column indexing
        - subset indexing

    This avoids enumerating every possible combination of
    d columns for every target.

    For d = 3 and a 77 x 1000 matrix, this is dramatically
    faster than brute-force itertools.combinations().
    """

    def __init__(
        self,
        matrix,
        defectives=3,
        progress_targets=50
    ):

        self.matrix = matrix
        self.d = defectives
        self.progress_targets = progress_targets

        self.rows, self.cols = matrix.shape()

        self.columns = []
        self.row_columns = []
        self.subset_index = {}

        self._build_indexes()


    # ============================================================
    # BUILD INDEXES
    # ============================================================

    def _build_indexes(self):

        print("=" * 70)
        print("BUILDING FAST DISJUNCTNESS INDEXES")
        print("=" * 70)

        start = time.time()

        # --------------------------------------------------------
        # Convert every column to a Python integer bitset
        # --------------------------------------------------------

        for c in range(self.cols):

            bits = 0

            for r in range(self.rows):

                if self.matrix.get(r, c):

                    bits |= (1 << r)

            self.columns.append(bits)


        # --------------------------------------------------------
        # Build row -> columns index
        #
        # row_columns[r] contains all columns having a 1
        # in row r.
        # --------------------------------------------------------

        self.row_columns = [
            []
            for _ in range(self.rows)
        ]

        for c, bits in enumerate(self.columns):

            current = bits

            while current:

                lowest_bit = (
                    current
                    &
                    -current
                )

                row = (
                    lowest_bit.bit_length()
                    - 1
                )

                self.row_columns[row].append(c)

                current ^= lowest_bit


        # --------------------------------------------------------
        # Build subset index.
        #
        # Every column has 7 bits.
        #
        # For every column, generate all subsets of its bits.
        #
        # subset_index[mask] = columns capable of covering mask
        #
        # The value is itself a bitset over column IDs.
        # --------------------------------------------------------

        for c, column_bits in enumerate(self.columns):

            subsets = self._generate_subsets(
                column_bits
            )

            column_id_bit = (
                1 << c
            )

            for subset in subsets:

                self.subset_index[subset] = (
                    self.subset_index.get(
                        subset,
                        0
                    )
                    |
                    column_id_bit
                )


        elapsed = time.time() - start

        print(
            "Columns indexed :",
            self.cols
        )

        print(
            "Rows indexed    :",
            self.rows
        )

        print(
            "Subset entries  :",
            len(self.subset_index)
        )

        print(
            "Index time      :",
            f"{elapsed:.4f} sec"
        )

        print(
            "✅ Index construction complete"
        )


    # ============================================================
    # GENERATE ALL SUBSETS OF A COLUMN
    # ============================================================

    @staticmethod
    def _generate_subsets(bits):

        subsets = [0]

        current_bits = []

        current = bits

        while current:

            lowest_bit = (
                current
                &
                -current
            )

            current_bits.append(
                lowest_bit
            )

            current ^= lowest_bit


        # Every column normally has 7 ones,
        # so this produces at most 2^7 = 128 subsets.

        for bit in current_bits:

            existing = list(subsets)

            for subset in existing:

                subsets.append(
                    subset | bit
                )

        return subsets


    # ============================================================
    # EXACT VERIFICATION
    # ============================================================

    def verify_exact(self):

        print()
        print("=" * 70)
        print("OPTIMIZED EXACT 3-DISJUNCTNESS VERIFICATION")
        print("=" * 70)

        print(
            "Rows       :",
            self.rows
        )

        print(
            "Columns    :",
            self.cols
        )

        print(
            "Defectives :",
            self.d
        )

        print()

        start = time.time()

        # --------------------------------------------------------
        # Currently optimized specifically for d = 3.
        # --------------------------------------------------------

        if self.d != 3:

            raise NotImplementedError(
                "This optimized verifier currently supports "
                "defectives=3 only."
            )


        # --------------------------------------------------------
        # Check every target bottle.
        # --------------------------------------------------------

        for target in range(self.cols):

            target_bits = self.columns[target]

            # ----------------------------------------------------
            # Pick a row belonging to the target.
            #
            # We choose the rarest row to minimize candidates.
            # ----------------------------------------------------

            target_rows = []

            current = target_bits

            while current:

                lowest_bit = (
                    current
                    &
                    -current
                )

                row = (
                    lowest_bit.bit_length()
                    - 1
                )

                target_rows.append(row)

                current ^= lowest_bit


            target_rows.sort(
                key=lambda r: len(
                    self.row_columns[r]
                )
            )


            # ----------------------------------------------------
            # Any covering triple must contain at least one
            # column having a 1 in the selected pivot row.
            # ----------------------------------------------------

            pivot_row = target_rows[0]

            pivot_candidates = self.row_columns[
                pivot_row
            ]


            for a in pivot_candidates:

                # Cannot use target itself.
                if a == target:
                    continue


                a_bits = self.columns[a]


                # ------------------------------------------------
                # Check whether a already covers target.
                # ------------------------------------------------

                remaining_after_a = (
                    target_bits
                    &
                    ~a_bits
                )


                if remaining_after_a == 0:

                    # a alone covers target.
                    #
                    # We need two additional distinct columns.
                    # Any two other columns will complete a
                    # covering triple.

                    print()
                    print("=" * 70)
                    print("❌ DISJUNCTNESS VIOLATION")
                    print("=" * 70)

                    print(
                        "Target :",
                        target
                    )

                    print(
                        "Cover  :",
                        (a,)
                    )

                    print(
                        "Reason : one column already covers "
                        "the target"
                    )

                    return False


                # ------------------------------------------------
                # Find a remaining target row.
                #
                # Column b must contain this row.
                # Again choose the rarest remaining row.
                # ------------------------------------------------

                remaining_rows = []

                current = remaining_after_a

                while current:

                    lowest_bit = (
                        current
                        &
                        -current
                    )

                    row = (
                        lowest_bit.bit_length()
                        - 1
                    )

                    remaining_rows.append(row)

                    current ^= lowest_bit


                remaining_rows.sort(
                    key=lambda r: len(
                        self.row_columns[r]
                    )
                )


                required_row = remaining_rows[0]


                # ------------------------------------------------
                # b must cover required_row.
                # ------------------------------------------------

                for b in self.row_columns[
                    required_row
                ]:

                    if b == target:
                        continue

                    if b == a:
                        continue


                    b_bits = self.columns[b]


                    remaining_after_b = (
                        remaining_after_a
                        &
                        ~b_bits
                    )


                    # ------------------------------------------------
                    # If nothing remains, a+b already cover target.
                    # We can choose any third distinct column.
                    # ------------------------------------------------

                    if remaining_after_b == 0:

                        print()
                        print("=" * 70)
                        print("❌ DISJUNCTNESS VIOLATION")
                        print("=" * 70)

                        print(
                            "Target :",
                            target
                        )

                        print(
                            "Cover  :",
                            (a, b)
                        )

                        print(
                            "Reason : two columns cover "
                            "the entire target"
                        )

                        return False


                    # ------------------------------------------------
                    # Find whether ANY column can cover the
                    # remaining bits.
                    #
                    # subset_index[remaining] gives all columns
                    # containing every required bit.
                    # ------------------------------------------------

                    possible_c = (
                        self.subset_index.get(
                            remaining_after_b,
                            0
                        )
                    )


                    # Remove target, a and b from candidates.
                    possible_c &= ~(
                        (1 << target)
                        |
                        (1 << a)
                        |
                        (1 << b)
                    )


                    if possible_c:

                        c_bit = (
                            possible_c
                            &
                            -possible_c
                        )

                        c = (
                            c_bit.bit_length()
                            - 1
                        )


                        print()
                        print("=" * 70)
                        print("❌ DISJUNCTNESS VIOLATION")
                        print("=" * 70)

                        print(
                            "Target :",
                            target
                        )

                        print(
                            "Cover  :",
                            (a, b, c)
                        )

                        print(
                            "Target bits:",
                            target_bits
                        )

                        print(
                            "Union bits :",
                            (
                                a_bits
                                |
                                b_bits
                                |
                                self.columns[c]
                            )
                        )

                        print(
                            "❌ Found 3 columns covering target"
                        )

                        return False


            # ----------------------------------------------------
            # Progress
            # ----------------------------------------------------

            if (
                (target + 1)
                %
                self.progress_targets
                == 0
                or
                target == self.cols - 1
            ):

                elapsed = time.time() - start

                percent = (
                    (target + 1)
                    /
                    self.cols
                    *
                    100
                )

                rate = (
                    (target + 1)
                    /
                    elapsed
                    if elapsed > 0
                    else 0
                )

                remaining = (
                    self.cols
                    -
                    (target + 1)
                )

                eta = (
                    remaining / rate
                    if rate > 0
                    else 0
                )

                print(
                    f"[PROGRESS] "
                    f"{percent:6.2f}% | "
                    f"Targets "
                    f"{target + 1}/"
                    f"{self.cols} | "
                    f"{rate:.2f} targets/sec | "
                    f"ETA {eta:.2f} sec"
                )


        # ========================================================
        # SUCCESS
        # ========================================================

        elapsed = time.time() - start

        print()
        print("=" * 70)
        print("✅ EXACT 3-DISJUNCTNESS VERIFIED")
        print("=" * 70)

        print(
            "Targets checked :",
            self.cols
        )

        print(
            "Time            :",
            f"{elapsed:.4f} sec"
        )

        print(
            "Result          :",
            "VALID"
        )

        return True