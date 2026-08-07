from commands import COMMAND_NAMES



def tokenize(code):


    tokens = []



    # =========================
    # Normalizar texto
    # =========================

    code = code.lower()



    # Separar puntos como final
    # de instrucción

    code = code.replace(
        ".",
        "\n"
    )



    lines = code.split("\n")





    # =========================
    # Procesar líneas
    # =========================

    for line in lines:



        line = line.strip()



        if not line:

            continue





        # =========================
        # Comentarios
        # =========================

        if "#" in line:


            # No borrar comentarios
            # dentro de strings

            quote_count = line.count('"')


            if quote_count % 2 == 0:

                line = line.split(
                    "#"
                )[0].strip()



        if not line:

            continue






        # =========================
        # Normalizar espacios
        # respetando strings
        # =========================

        parts = []

        current = ""

        inside_string = False



        for char in line:


            if char == '"':

                inside_string = not inside_string


                current += char


            elif char == " " and not inside_string:


                if current:

                    parts.append(
                        current
                    )

                    current = ""


            else:

                current += char





        if current:

            parts.append(
                current
            )



        command = " ".join(
            parts
        )







        # =========================
        # Validar comando
        # =========================

        valid = False



        for name in COMMAND_NAMES:


            if command.startswith(
                name
            ):

                valid = True

                break





        # Guardar token

        if valid:

            tokens.append(
                command
            )

        else:

            # Guardar igualmente
            # para que parser pueda
            # mostrar errores

            tokens.append(
                command
            )




    return tokens