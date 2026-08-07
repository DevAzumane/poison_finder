import itertools
import random
import time


class DisjunctnessVerifier:
    """
    Verifies a Kautz-Singleton matrix
    for d-disjunctness.

    d = number of defective / poison bottles.

    Supports:
        - exact verification
        - random verification
        - progress logging
    """

    def __init__(
        self,
        matrix,
        defectives=3,
        log_interval=50
    ):

        self.matrix = matrix
        self.d = defectives
        self.log_interval = log_interval

        self.rows, self.cols = matrix.shape()

    # ============================================================
    # EXACT VERIFICATION
    # ============================================================

    def verify_exact(self):

        print("=" * 70)
        print("EXACT d-DISJUNCTNESS VERIFICATION")
        print("=" * 70)

        print(f"Matrix rows       : {self.rows}")
        print(f"Matrix columns    : {self.cols}")
        print(f"Defectives (d)    : {self.d}")
        print()

        start_time = time.time()

        total_combinations = (
            self.cols
            * self._combination_count(
                self.cols - 1,
                self.d
            )
        )

        print(
            f"Total target/combinations to check: "
            f"{total_combinations:,}"
        )

        print()

        checked = 0

        for target in range(self.cols):

            target_start = time.time()

            others = [
                i
                for i in range(self.cols)
                if i != target
            ]

            target_combinations = self._combination_count(
                self.cols - 1,
                self.d
            )

            print(
                f"[START] Target {target + 1}/{self.cols}"
            )

            for combo in itertools.combinations(
                others,
                self.d
            ):

                checked += 1

                if self._covered(
                    target,
                    combo
                ):

                    elapsed = time.time() - start_time

                    print()
                    print("=" * 70)
                    print("❌ DISJUNCTNESS VIOLATION")
                    print("=" * 70)

                    print(f"Target       : {target}")
                    print(f"Cover        : {combo}")
                    print(f"Checked      : {checked:,}")
                    print(f"Elapsed      : {elapsed:.2f} sec")

                    print("=" * 70)

                    return False

                # ------------------------------------------------
                # Periodic progress
                # ------------------------------------------------

                if (
                    checked % 1_000_000 == 0
                ):

                    elapsed = (
                        time.time()
                        -
                        start_time
                    )

                    rate = (
                        checked / elapsed
                        if elapsed > 0
                        else 0
                    )

                    remaining = (
                        total_combinations
                        -
                        checked
                    )

                    eta = (
                        remaining / rate
                        if rate > 0
                        else 0
                    )

                    percent = (
                        checked
                        /
                        total_combinations
                        *
                        100
                    )

                    print(
                        f"[PROGRESS] "
                        f"{percent:6.2f}% | "
                        f"checked={checked:,}/{total_combinations:,} | "
                        f"rate={rate:,.0f}/sec | "
                        f"ETA={eta:.1f} sec"
                    )

            target_elapsed = (
                time.time()
                -
                target_start
            )

            print(
                f"[DONE] Target {target + 1}/{self.cols} | "
                f"time={target_elapsed:.2f} sec"
            )

        total_elapsed = (
            time.time()
            -
            start_time
        )

        print()
        print("=" * 70)
        print("✅ EXACT d-DISJUNCTNESS VERIFIED")
        print("=" * 70)

        print(f"Targets checked : {self.cols}")
        print(f"Combinations    : {checked:,}")
        print(f"Total time      : {total_elapsed:.2f} sec")

        if total_elapsed > 0:

            print(
                f"Average rate    : "
                f"{checked / total_elapsed:,.0f} checks/sec"
            )

        print("=" * 70)

        return True

    # ============================================================
    # COVER TEST
    # ============================================================

    def _covered(
        self,
        target,
        combo
    ):

        """
        Returns True if the union of combo columns
        completely covers the target column.
        """

        for r in range(self.rows):

            target_bit = self.matrix.get(
                r,
                target
            )

            if target_bit == 1:

                covered = False

                for c in combo:

                    if self.matrix.get(
                        r,
                        c
                    ):

                        covered = True
                        break

                if not covered:

                    return False

        return True

    # ============================================================
    # RANDOM VERIFICATION
    # ============================================================

    def verify_random(
        self,
        trials=10000
    ):

        print("=" * 70)
        print("RANDOM d-DISJUNCTNESS VERIFICATION")
        print("=" * 70)

        print(f"Trials       : {trials}")
        print(f"Defectives   : {self.d}")
        print()

        start_time = time.time()

        for trial in range(1, trials + 1):

            target = random.randrange(
                self.cols
            )

            others = [
                i
                for i in range(self.cols)
                if i != target
            ]

            combo = random.sample(
                others,
                self.d
            )

            if self._covered(
                target,
                combo
            ):

                print()
                print("❌ RANDOM TEST FAILED")
                print(
                    f"Trial  : {trial}"
                )
                print(
                    f"Target : {target}"
                )
                print(
                    f"Cover  : {combo}"
                )

                return False

            if (
                trial % self.log_interval == 0
            ):

                elapsed = (
                    time.time()
                    -
                    start_time
                )

                percent = (
                    trial
                    /
                    trials
                    *
                    100
                )

                print(
                    f"[PROGRESS] "
                    f"{percent:6.2f}% | "
                    f"{trial:,}/{trials:,} trials"
                )

        elapsed = (
            time.time()
            -
            start_time
        )

        print()
        print(
            f"✅ Random verification passed "
            f"({trials:,} trials)"
        )

        print(
            f"Time: {elapsed:.2f} sec"
        )

        return True

    # ============================================================
    # COMBINATION COUNT
    # ============================================================

    @staticmethod
    def _combination_count(
        n,
        r
    ):

        if r > n:
            return 0

        return (
            n
            * (n - 1)
            * (n - 2)
            // 6
            if r == 3
            else __import__("math").comb(n, r)
        )