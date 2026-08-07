import sympy


def generate_fields():

    fields = []


    # GF(2^m)

    for m in range(1,9):

        fields.append(
            {
                "field_type":"binary",
                "field_bits":m,
                "field_size":2**m
            }
        )


    # Prime fields

    for p in list(
        sympy.primerange(3,100)
    ):

        fields.append(
            {
                "field_type":"prime",
                "field_size":p
            }
        )


    return fields



def generate_candidates(
    bottles,
    poison_count
):

    candidates=[]


    fields = generate_fields()


    for field in fields:


        q = field["field_size"]


        # dynamic k

        k = 1


        while q**k < bottles:

            k += 1



        # try larger k also

        for message_length in range(
            k,
            k+10
        ):


            if q**message_length < bottles:

                continue



            for n in range(
                message_length+1,
                q
            ):


                distance = (
                    n-message_length+1
                )


                candidates.append(

                    {
                        **field,

                        "message_length":
                            message_length,

                        "codeword_length":
                            n,

                        "distance":
                            distance,

                        "tests":
                            q*n
                    }

                )


    return candidates