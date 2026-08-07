import time
import numpy as np
from ortools.sat.python import cp_model


class CPSATDisjunctnessVerifier:
    """
    Exact CP-SAT verifier for d-disjunctness.

    For every target column t, CP-SAT searches for a set of
    at most d OTHER columns whose OR covers every 1 in t.

    FEASIBLE / OPTIMAL:
        Counterexample found -> NOT d-disjunct.

    INFEASIBLE:
        Target is proven safe.

    UNKNOWN:
        Target was NOT proven. Validation stops.
    """

    def __init__(
        self,
        matrix,
        defectives=3,
        time_limit=None
    ):

        self.matrix = matrix
        self.d = defectives
        self.time_limit = time_limit

        self.rows, self.cols = matrix.shape()

        self.binary = self._materialize_matrix()


    # ==========================================================
    # MATERIALIZE MATRIX
    # ==========================================================

    def _materialize_matrix(self):

        binary = np.zeros(
            (self.rows, self.cols),
            dtype=np.uint8
        )

        for r in range(self.rows):

            for c in range(self.cols):

                binary[r, c] = int(
                    self.matrix.get(r, c)
                )

        return binary


    # ==========================================================
    # FIND COUNTEREXAMPLE
    # ==========================================================

    def _find_counterexample(self, target):

        model = cp_model.CpModel()


        # ------------------------------------------------------
        # Rows containing 1 in target
        # ------------------------------------------------------

        target_rows = np.flatnonzero(
            self.binary[:, target]
        )


        # ------------------------------------------------------
        # Candidate covering columns
        # ------------------------------------------------------

        candidates = []

        for c in range(self.cols):

            if c == target:
                continue

            if np.any(
                self.binary[target_rows, c]
            ):
                candidates.append(c)


        # Nothing can cover target
        if not candidates:

            return {
                "status": "INFEASIBLE",
                "cover": None
            }


        # ------------------------------------------------------
        # Decision variables
        # ------------------------------------------------------

        x = {
            c: model.NewBoolVar(
                f"x_{c}"
            )
            for c in candidates
        }


        # At most d columns
        model.Add(
            sum(
                x[c]
                for c in candidates
            )
            <= self.d
        )


        # ------------------------------------------------------
        # Coverage constraints
        # ------------------------------------------------------

        for r in target_rows:

            covering_columns = [
                c
                for c in candidates
                if self.binary[r, c] == 1
            ]


            if not covering_columns:

                return {
                    "status": "INFEASIBLE",
                    "cover": None
                }


            model.Add(
                sum(
                    x[c]
                    for c in covering_columns
                )
                >= 1
            )


        # ------------------------------------------------------
        # Solve
        # ------------------------------------------------------

        solver = cp_model.CpSolver()

        if self.time_limit is not None:

            solver.parameters.max_time_in_seconds = (
                self.time_limit
            )

        solver.parameters.num_search_workers = 1


        status = solver.Solve(model)


        # ------------------------------------------------------
        # Counterexample found
        # ------------------------------------------------------

        if status in (
            cp_model.FEASIBLE,
            cp_model.OPTIMAL
        ):

            selected = [
                c
                for c in candidates
                if solver.Value(x[c]) == 1
            ]

            return {
                "status": "COUNTEREXAMPLE",
                "cover": selected
            }


        # ------------------------------------------------------
        # Proven impossible
        # ------------------------------------------------------

        if status == cp_model.INFEASIBLE:

            return {
                "status": "INFEASIBLE",
                "cover": None
            }


        # ------------------------------------------------------
        # UNKNOWN
        # ------------------------------------------------------

        return {
            "status": "UNKNOWN",
            "cover": None
        }


    # ==========================================================
    # VERIFY ENTIRE MATRIX
    # ==========================================================

    def verify(self):

        print()
        print("=" * 70)
        print("PHASE 8 - CP-SAT EXACT 3-DISJUNCTNESS VALIDATION")
        print("=" * 70)

        print(
            f"Rows        : {self.rows}"
        )

        print(
            f"Columns     : {self.cols}"
        )

        print(
            f"Defectives  : {self.d}"
        )

        print()


        start = time.perf_counter()


        for target in range(self.cols):

            result = self._find_counterexample(
                target
            )


            # --------------------------------------------------
            # COUNTEREXAMPLE
            # --------------------------------------------------

            if result["status"] == "COUNTEREXAMPLE":

                elapsed = (
                    time.perf_counter()
                    - start
                )

                print()
                print("=" * 70)
                print("❌ COUNTEREXAMPLE FOUND")
                print("=" * 70)

                print(
                    f"Target column : {target}"
                )

                print(
                    f"Cover columns : {result['cover']}"
                )

                print(
                    f"Elapsed time  : {elapsed:.4f} sec"
                )

                print()

                print(
                    f"❌ MATRIX IS NOT "
                    f"{self.d}-DISJUNCT"
                )

                print("=" * 70)

                return {
                    "valid": False,
                    "status": "COUNTEREXAMPLE",
                    "target": target,
                    "counterexample": result["cover"],
                    "time": elapsed
                }


            # --------------------------------------------------
            # UNKNOWN
            # --------------------------------------------------

            if result["status"] == "UNKNOWN":

                elapsed = (
                    time.perf_counter()
                    - start
                )

                print()
                print("=" * 70)
                print("⚠️ CP-SAT COULD NOT PROVE TARGET")
                print("=" * 70)

                print(
                    f"Target column : {target}"
                )

                print(
                    f"Elapsed time  : {elapsed:.4f} sec"
                )

                print()
                print(
                    "Validation is INCOMPLETE."
                )

                print(
                    "Do NOT claim d-disjunctness."
                )

                print("=" * 70)

                return {
                    "valid": False,
                    "status": "UNKNOWN",
                    "target": target,
                    "counterexample": None,
                    "time": elapsed
                }


            # --------------------------------------------------
            # PROGRESS
            # --------------------------------------------------

            if (
                (target + 1) % 25 == 0
                or target == self.cols - 1
            ):

                elapsed = (
                    time.perf_counter()
                    - start
                )

                rate = (
                    (target + 1)
                    / elapsed
                )

                remaining = (
                    self.cols
                    - (target + 1)
                )

                eta = (
                    remaining / rate
                    if rate > 0
                    else 0
                )

                progress = (
                    (target + 1)
                    / self.cols
                    * 100
                )

                print(
                    f"[CP-SAT] "
                    f"{progress:6.2f}% | "
                    f"{target + 1}/{self.cols} targets | "
                    f"{rate:.2f} targets/sec | "
                    f"ETA {eta:.2f} sec"
                )


        # ------------------------------------------------------
        # COMPLETE SUCCESS
        # ------------------------------------------------------

        elapsed = (
            time.perf_counter()
            - start
        )

        print()
        print("=" * 70)
        print("✅ CP-SAT CERTIFICATION COMPLETE")
        print("=" * 70)

        print(
            f"Targets checked : {self.cols}"
        )

        print(
            f"Time            : {elapsed:.4f} sec"
        )

        print()

        print(
            f"✅ {self.rows} × {self.cols} MATRIX "
            f"IS EXACTLY {self.d}-DISJUNCT"
        )

        print()
        print("No counterexample exists.")
        print("=" * 70)


        return {
            "valid": True,
            "status": "CERTIFIED",
            "target": None,
            "counterexample": None,
            "time": elapsed
        }