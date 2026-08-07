import random


class PoisonSimulator:
    """
    Simulates poison bottle experiments
    using an implicit testing matrix.
    """

    def __init__(
        self,
        matrix,
        poison_count=3
    ):

        self.matrix = matrix
        self.poison_count = poison_count

        self.rows, self.columns = (
            matrix.shape()
        )

        if poison_count <= 0:
            raise ValueError(
                "poison_count must be positive"
            )

        if poison_count > self.columns:
            raise ValueError(
                "poison_count cannot exceed number of bottles"
            )


    def choose_poison_bottles(self):

        bottles = list(
            range(self.columns)
        )

        self.poison_bottles = random.sample(
            bottles,
            self.poison_count
        )

        return self.poison_bottles


    def run_tests(
        self,
        poison_bottles
    ):

        if len(poison_bottles) != self.poison_count:
            raise ValueError(
                "Number of poison bottles does not match poison_count"
            )

        results = []

        for r in range(self.rows):

            outcome = 0

            for bottle in poison_bottles:

                if self.matrix.get(
                    r,
                    bottle
                ):

                    outcome = 1
                    break

            results.append(outcome)

        return results