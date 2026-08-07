from models.instruction import Instruction
from commands import *
from words import *


def parse_messi_value(value):

    try:
        return int(value)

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



def parse_condition(condition):

    parts = condition.split()


    variable = parts[0]
    operator = parts[1]

    value = parts[2]


    try:
        value = int(value)

    except:
        pass


    return [
        variable,
        operator,
        value
    ]





def parse(tokens):

    instructions = []

    i = 0


    while i < len(tokens):

        token = tokens[i].strip()


        if not token:
            i += 1
            continue



        # =========================
        # INICIO / FIN PROGRAMA
        # =========================

        if token.startswith(PROGRAM_START):
            i += 1
            continue


        if token.startswith(PROGRAM_END):
            break




        # =========================
        # CREAR VARIABLE
        # =========================

        if token.startswith(CREATE_VARIABLE):


            data = token.replace(
                CREATE_VARIABLE,
                ""
            ).strip()


            parts = data.split("=")


            name = parts[0].strip()

            value_text = parts[1].strip()



            if value_text.isidentifier():

                instructions.append(
                    Instruction(
                        "CREATE_COPY",
                        [
                            name,
                            value_text
                        ]
                    )
                )


            else:

                instructions.append(
                    Instruction(
                        "CREATE",
                        [
                            name,
                            parse_messi_value(value_text)
                        ]
                    )
                )






        # =========================
        # OPERACIONES
        # =========================

        elif token.startswith(ADD):

            data = token.replace(
                ADD,
                ""
            ).strip().split()


            instructions.append(
                Instruction(
                    "ADD",
                    [
                        data[0],
                        data[1]
                    ]
                )
            )



        elif token.startswith(SUBTRACT):

            data = token.replace(
                SUBTRACT,
                ""
            ).strip().split()


            instructions.append(
                Instruction(
                    "SUBTRACT",
                    [
                        data[0],
                        data[1]
                    ]
                )
            )



        elif token.startswith(MULTIPLY):

            data = token.replace(
                MULTIPLY,
                ""
            ).strip().split()


            instructions.append(
                Instruction(
                    "MULTIPLY",
                    [
                        data[0],
                        data[1]
                    ]
                )
            )



        elif token.startswith(DIVIDE):

            data = token.replace(
                DIVIDE,
                ""
            ).strip().split()


            instructions.append(
                Instruction(
                    "DIVIDE",
                    [
                        data[0],
                        data[1]
                    ]
                )
            )






        # =========================
        # PRINT
        # =========================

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





        # =========================
        # INPUT
        # =========================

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






        # =========================
        # IF
        # =========================

        elif token.startswith(IF_START):


            condition = parse_condition(
                token.replace(
                    IF_START,
                    ""
                ).strip()
            )


            instruction = Instruction(
                "IF",
                condition,
                []
            )


            instruction.else_if = []
            instruction.else_body = []


            i += 1



            while i < len(tokens):

                current = tokens[i].strip()


                if current.startswith(IF_END):
                    break


                if current.startswith(ELSE_IF):
                    break


                if current.startswith(ELSE):
                    break


                instruction.body += parse(
                    [current]
                )


                i += 1





            while i < len(tokens) and tokens[i].startswith(ELSE_IF):


                condition = parse_condition(
                    tokens[i].replace(
                        ELSE_IF,
                        ""
                    ).strip()
                )


                i += 1


                body = []



                while i < len(tokens):

                    current = tokens[i].strip()


                    if current.startswith(IF_END):
                        break


                    if current.startswith(ELSE_IF):
                        break


                    if current.startswith(ELSE):
                        break


                    body += parse(
                        [current]
                    )


                    i += 1



                instruction.else_if.append(
                    {
                        "condition": condition,
                        "body": body
                    }
                )





            if i < len(tokens) and tokens[i].startswith(ELSE):

                i += 1


                while i < len(tokens):

                    current = tokens[i].strip()


                    if current.startswith(IF_END):
                        break


                    instruction.else_body += parse(
                        [current]
                    )


                    i += 1



            instructions.append(
                instruction
            )






        # =========================
        # WHILE
        # =========================

        elif token.startswith(WHILE_START):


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


                if current.startswith(WHILE_END):
                    break


                body += parse(
                    [current]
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