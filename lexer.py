from commands import COMMAND_NAMES


def tokenize(code):

    tokens = []


    # Convertir todo a minúsculas
    code = code.lower()


    # Separar instrucciones por línea y punto
    code = code.replace(".", "\n")

    commands = code.split("\n")



    for command in commands:

        command = command.strip()


        # Ignorar espacios vacíos
        if not command:
            continue



        # Eliminar comentarios
        if "#" in command:

            command = command.split("#")[0].strip()


        if not command:
            continue




        # Verificar que sea un comando válido
        valid_command = False


        for name in COMMAND_NAMES:

            if command.startswith(name):

                valid_command = True
                break



        # Guardar comando
        if valid_command:

            tokens.append(command)


        else:

            tokens.append(command)



    return tokens