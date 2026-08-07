def required_distance(n, defectives):
    """
    Kautz-Singleton sufficient condition.

    A q-ary code with length n and distance D
    produces a d-disjunct binary matrix when:

        D > n * (d - 1) / d
    """

    return (
        n * (defectives - 1)
    ) / defectives


def valid_candidate(
    candidate,
    bottles,
    poison_count
):

    q = candidate["field_size"]

    k = candidate["message_length"]

    n = candidate["codeword_length"]


    # --------------------------------------------------------
    # 1. Enough RS messages to represent all bottles
    # --------------------------------------------------------

    if q ** k < bottles:

        return False


    # --------------------------------------------------------
    # 2. Codeword must fit inside the field
    # --------------------------------------------------------

    if n >= q:

        return False


    # --------------------------------------------------------
    # 3. Reed-Solomon minimum distance
    # --------------------------------------------------------

    distance = (
        n - k + 1
    )


    # --------------------------------------------------------
    # 4. Kautz-Singleton d-disjunctness condition
    # --------------------------------------------------------

    required = required_distance(
        n,
        poison_count
    )


    if distance <= required:

        return False


    return True


def filter_candidates(
    candidates,
    bottles,
    poison_count
):

    return [

        candidate

        for candidate in candidates

        if valid_candidate(
            candidate,
            bottles,
            poison_count
        )

    ]