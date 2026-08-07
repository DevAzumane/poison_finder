from finite_field.field_factory import create_field
from reed_solomon.evaluation_encoder import EvaluationEncoder
from kautz_singleton.implicit_matrix import ImplicitMatrix


class RSMatrixGenerator:
    """
    Generates the Reed-Solomon +
    Kautz-Singleton testing matrix.
    """

    def __init__(
        self,
        items,
        candidate
    ):

        self.items = items

        self.field = create_field(
            candidate
        )

        self.k = candidate[
            "message_length"
        ]

        self.n = candidate[
            "codeword_length"
        ]

        self.encoder = EvaluationEncoder(
            self.k,
            self.n,
            self.field
        )


    def generate_messages(self):

        messages = []

        q = self.field.field_size

        for item in range(
            self.items
        ):

            value = item

            message = []

            for _ in range(
                self.k
            ):

                message.append(
                    value % q
                )

                value //= q

            messages.append(
                message
            )

        return messages


    def generate(self):

        messages = (
            self.generate_messages()
        )

        codewords = []

        for message in messages:

            codeword = (
                self.encoder.encode(
                    message
                )
            )

            codewords.append(
                codeword
            )

        matrix = ImplicitMatrix(
            codewords,
            self.field.field_size
        )

        print(
            "Generated:",
            matrix.shape()
        )

        return matrix