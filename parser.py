from models.instruction import Instruction
from commands import *
from words import *


# ==================================
# Valores MessiScript
# ==================================

def parse_messi_value(value):

    value = value.strip()


    # Strings
    if (
        value.startswith('"')
        and value.endswith('"')
    ):
        return value[1:-1]



    try:

        return int(value)

    except:

        pass



    try:

        return float(value)

    except:

        pass



    result = 0


    words = value.lower().split()


    for word in words:

        if word in NOUNS:

            result += 1


        elif word in ADJECTIVES:

            result *= 2


        elif word == CHANGE_SIGN:

            result *= -1



    return result





# ==================================
# Condiciones
# ==================================

def parse_condition(condition):

    parts = condition.split()


    if len(parts) < 3:

        return []



    left = parts[0]

    operator = parts[1]

    right = parts[2]



    if right.isidentifier():

        value = right

    else:

        value = parse_messi_value(
            right
        )


    return [
        left,
        operator,
        value
    ]






# ==================================
# Parser
# ==================================

def parse(tokens):

    instructions = []

    i = 0



    while i < len(tokens):


        token = tokens[i].strip()



        if not token:

            i += 1
            continue





        # ==========================
        # Programa
        # ==========================

        if token.startswith(PROGRAM_START):

            i += 1
            continue



        if token.startswith(PROGRAM_END):

            break







        # ==========================
        # FUNCIONES
        # ==========================

        if token.startswith(CREATE_FUNCTION):


            name = token.replace(
                CREATE_FUNCTION,
                ""
            ).strip()



            body = []


            i += 1



            while i < len(tokens):


                current = tokens[i].strip()



                if current.startswith(
                    END_FUNCTION
                ):

                    break



                parsed = parse(
                    [current]
                )


                body.extend(
                    parsed
                )



                i += 1





            function = Instruction(
                "FUNCTION",
                [name],
                body
            )


            function.set_metadata(
                "type",
                "function"
            )



            instructions.append(
                function
            )









        # ==========================
        # LLAMAR FUNCION
        # ==========================

        elif token.startswith(
            CALL_FUNCTION
        ):


            name = token.replace(
                CALL_FUNCTION,
                ""
            ).strip()



            instructions.append(
                Instruction(
                    "CALL",
                    [name]
                )
            )








        # ==========================
        # RETURN
        # ==========================

        elif token.startswith(RETURN):


            value = token.replace(
                RETURN,
                ""
            ).strip()



            instructions.append(
                Instruction(
                    "RETURN",
                    [
                        value
                    ]
                )
            )









        # ==========================
        # BREAK
        # ==========================

        elif token.startswith(BREAK):


            instructions.append(
                Instruction(
                    "BREAK"
                )
            )






        # ==========================
        # CONTINUE
        # ==========================

        elif token.startswith(CONTINUE):


            instructions.append(
                Instruction(
                    "CONTINUE"
                )
            )









        # ==========================
        # VARIABLES
        # ==========================

        elif token.startswith(
            CREATE_VARIABLE
        ):


            data = token.replace(
                CREATE_VARIABLE,
                ""
            ).strip()



            name, value = data.split(
                "=",
                1
            )



            name = name.strip()

            value = value.strip()



            if value.isidentifier():


                instructions.append(
                    Instruction(
                        "CREATE_COPY",
                        [
                            name,
                            value
                        ]
                    )
                )



            else:


                instructions.append(
                    Instruction(
                        "CREATE",
                        [
                            name,
                            parse_messi_value(
                                value
                            )
                        ]
                    )
                )









        # ==========================
        # OPERACIONES
        # ==========================

        elif token.startswith(ADD):

            args = token.replace(
                ADD,
                ""
            ).strip().split()



            instructions.append(
                Instruction(
                    "ADD",
                    args[:2]
                )
            )




        elif token.startswith(SUBTRACT):

            args = token.replace(
                SUBTRACT,
                ""
            ).strip().split()



            instructions.append(
                Instruction(
                    "SUBTRACT",
                    args[:2]
                )
            )




        elif token.startswith(MULTIPLY):

            args = token.replace(
                MULTIPLY,
                ""
            ).strip().split()



            instructions.append(
                Instruction(
                    "MULTIPLY",
                    args[:2]
                )
            )





        elif token.startswith(DIVIDE):

            args = token.replace(
                DIVIDE,
                ""
            ).strip().split()



            instructions.append(
                Instruction(
                    "DIVIDE",
                    args[:2]
                )
            )









        # ==========================
        # PRINT / INPUT
        # ==========================

        elif token.startswith(PRINT):


            instructions.append(
                Instruction(
                    "PRINT",
                    [
                        token.replace(
                            PRINT,
                            ""
                        ).strip()
                    ]
                )
            )





        elif token.startswith(INPUT):


            instructions.append(
                Instruction(
                    "INPUT",
                    [
                        token.replace(
                            INPUT,
                            ""
                        ).strip()
                    ]
                )
            )









        # ==========================
        # IF
        # ==========================

        elif token.startswith(IF_START):


            condition = parse_condition(
                token.replace(
                    IF_START,
                    ""
                ).strip()
            )


            instruction = Instruction(
                "IF",
                condition
            )


            i += 1



            while i < len(tokens):


                current = tokens[i].strip()



                if (
                    current.startswith(IF_END)
                    or current.startswith(ELSE_IF)
                    or current.startswith(ELSE)
                ):

                    break



                instruction.body.extend(
                    parse(
                        [current]
                    )
                )


                i += 1







            while (
                i < len(tokens)
                and tokens[i].startswith(ELSE_IF)
            ):


                condition = parse_condition(
                    tokens[i]
                    .replace(
                        ELSE_IF,
                        ""
                    )
                    .strip()
                )


                i += 1


                body = []



                while i < len(tokens):


                    current = tokens[i].strip()



                    if (
                        current.startswith(IF_END)
                        or current.startswith(ELSE_IF)
                        or current.startswith(ELSE)
                    ):

                        break



                    body.extend(
                        parse(
                            [current]
                        )
                    )


                    i += 1



                instruction.add_else_if(
                    condition,
                    body
                )







            if (
                i < len(tokens)
                and tokens[i].startswith(ELSE)
            ):


                i += 1



                while i < len(tokens):


                    current = tokens[i].strip()



                    if current.startswith(
                        IF_END
                    ):

                        break



                    instruction.else_body.extend(
                        parse(
                            [current]
                        )
                    )


                    i += 1





            instructions.append(
                instruction
            )









        # ==========================
        # WHILE
        # ==========================

        elif token.startswith(
            WHILE_START
        ):


            condition = parse_condition(
                token.replace(
                    WHILE_START,
                    ""
                ).strip()
            )


            body = []


            i += 1



            while i < len(tokens):


                current = tokens[i].strip()



                if current.startswith(
                    WHILE_END
                ):

                    break



                body.extend(
                    parse(
                        [current]
                    )
                )


                i += 1




            instructions.append(
                Instruction(
                    "WHILE",
                    condition,
                    body
                )
            )






        i += 1




    return instructions