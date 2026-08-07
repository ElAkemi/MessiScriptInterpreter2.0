class Instruction:


    def __init__(
        self,
        command,
        args=None,
        body=None,
        else_body=None
    ):

        # ==================================
        # Tipo de instrucción
        #
        # CREATE
        # ADD
        # IF
        # WHILE
        # FOR
        # FUNCTION
        # CALL
        # RETURN
        # ==================================

        self.command = command



        # ==================================
        # Argumentos principales
        #
        # Ej:
        #
        # CREATE:
        # ["goles", 10]
        #
        # IF:
        # ["goles", ">", 5]
        #
        # CALL:
        # ["sumar", 10]
        #
        # FOR:
        # ["i", 0, 10]
        # ==================================

        self.args = args if args else []



        # ==================================
        # Bloque de instrucciones
        #
        # IF
        # WHILE
        # FOR
        # FUNCTION
        # ==================================

        self.body = body if body else []



        # ==================================
        # ELSE IF
        #
        # [
        #   {
        #       "condition": [...],
        #       "body": [...]
        #   }
        # ]
        # ==================================

        self.else_if = []



        # ==================================
        # ELSE
        # ==================================

        self.else_body = else_body if else_body else []



        # ==================================
        # Parámetros de funciones
        #
        # Ej:
        #
        # crea jugada messi sumar numero
        #
        # parameters:
        # ["numero"]
        #
        # ==================================

        self.parameters = []



        # ==================================
        # Valor retornado
        #
        # RETURN
        #
        # ==================================

        self.return_value = None



        # ==================================
        # Información extra
        #
        # Para:
        #
        # Variables
        # Listas
        # Funciones
        # For
        #
        # ==================================

        self.metadata = {}





    # ==================================
    # Agregar instrucción al cuerpo
    # ==================================

    def add_instruction(
        self,
        instruction
    ):

        self.body.append(
            instruction
        )





    # ==================================
    # Agregar ELSE IF
    # ==================================

    def add_else_if(
        self,
        condition,
        body
    ):

        self.else_if.append(
            {
                "condition": condition,
                "body": body
            }
        )





    # ==================================
    # Agregar ELSE
    # ==================================

    def add_else_instruction(
        self,
        instruction
    ):

        self.else_body.append(
            instruction
        )





    # ==================================
    # Parámetros función
    # ==================================

    def add_parameter(
        self,
        parameter
    ):

        self.parameters.append(
            parameter
        )





    # ==================================
    # Metadata
    # ==================================

    def set_metadata(
        self,
        key,
        value
    ):

        self.metadata[key] = value





    def get_metadata(
        self,
        key
    ):

        return self.metadata.get(
            key
        )





    # ==================================
    # Retorno
    # ==================================

    def set_return(
        self,
        value
    ):

        self.return_value = value





    def get_return(
        self
    ):

        return self.return_value





    # ==================================
    # Representación
    # ==================================

    def __repr__(self):

        result = (
            f"{self.command}: {self.args}"
        )



        if self.body:

            result += (
                f" BODY={self.body}"
            )



        if self.else_if:

            result += (
                f" ELSE_IF={self.else_if}"
            )



        if self.else_body:

            result += (
                f" ELSE={self.else_body}"
            )



        if self.parameters:

            result += (
                f" PARAMS={self.parameters}"
            )



        if self.return_value is not None:

            result += (
                f" RETURN={self.return_value}"
            )



        if self.metadata:

            result += (
                f" META={self.metadata}"
            )



        return result