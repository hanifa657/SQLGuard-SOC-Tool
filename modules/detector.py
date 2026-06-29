import re



def detect_attack(user_input):

    """
    Checks user input for
    common SQL injection patterns.

    Returns:
    HIGH  -> suspicious attack detected
    LOW   -> normal input
    """


    sql_patterns = [

        r"'",

        r"--",

        r"or\s+1=1",

        r"union",

        r"select",

        r"drop",

        r"insert",

        r"delete"

    ]



    try:


        for pattern in sql_patterns:


            if re.search(
                pattern,
                user_input.lower()
            ):


                return "HIGH"



        return "LOW"



    except Exception as error:


        print(
            "[Detector Error]",
            error
        )


        return "LOW"