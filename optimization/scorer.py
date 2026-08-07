def score_candidate(candidate):

    return (
        candidate["tests"],
        -candidate["distance"],
        candidate["field_size"],
        candidate["message_length"]
    )