class Instruction:


    def __init__(
        self,
        command,
        args=None,
        body=None,
        else_body=None
    ):

        # Nombre de la instrucción
        self.command = command


        # Argumentos
        # Ej:
        # ADD -> ["goles", 5]
        # IF -> ["goles", ">", 10]
        self.args = args if args else []



        # Bloque principal
        # IF verdadero
        # WHILE
        # Funciones
        self.body = body if body else []



        # Lista de ELSE IF
        #
        # Cada elemento:
        #
        # {
        #   "condition": ["goles", "==", 10],
        #   "body": [...]
        # }
        #

        self.else_if = []



        # Bloque ELSE final

        self.else_body = else_body if else_body else []





    def add_instruction(self, instruction):

        self.body.append(
            instruction
        )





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





    def add_else_instruction(
        self,
        instruction
    ):

        self.else_body.append(
            instruction
        )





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



        return result