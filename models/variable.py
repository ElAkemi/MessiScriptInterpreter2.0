class Variable:


    def __init__(
        self,
        name,
        value=0
    ):

        self.name = name
        self.value = value



    # ==================================
    # Cambiar valor
    # ==================================

    def set_value(
        self,
        value
    ):

        self.value = value





    # ==================================
    # Obtener valor
    # ==================================

    def get_value(
        self
    ):

        return self.value





    # ==================================
    # Operaciones matemáticas
    # ==================================

    def add(
        self,
        value
    ):

        try:

            self.value += value

        except TypeError:

            print(
                f"Error: no se puede sumar {value} a {self.name}"
            )





    def subtract(
        self,
        value
    ):

        try:

            self.value -= value

        except TypeError:

            print(
                f"Error: no se puede restar {value} a {self.name}"
            )





    def multiply(
        self,
        value
    ):

        try:

            self.value *= value

        except TypeError:

            print(
                f"Error: no se puede multiplicar {self.name}"
            )





    def divide(
        self,
        value
    ):

        if value == 0:

            print(
                "Error: no se puede dividir entre cero"
            )

            return



        try:

            self.value /= value

        except TypeError:

            print(
                f"Error: no se puede dividir {self.name}"
            )





    # ==================================
    # Listas
    # ==================================

    def append(
        self,
        value
    ):

        if isinstance(
            self.value,
            list
        ):

            self.value.append(
                value
            )

        else:

            print(
                f"Error: {self.name} no es una lista"
            )





    def remove(
        self,
        value
    ):

        if isinstance(
            self.value,
            list
        ):

            if value in self.value:

                self.value.remove(
                    value
                )

            else:

                print(
                    f"Error: {value} no existe en {self.name}"
                )


        else:

            print(
                f"Error: {self.name} no es una lista"
            )





    def size(
        self
    ):

        if isinstance(
            self.value,
            list
        ):

            return len(
                self.value
            )


        return 0





    # ==================================
    # Copiar variable
    # ==================================

    def copy(
        self
    ):

        if isinstance(
            self.value,
            list
        ):

            return Variable(
                self.name,
                self.value.copy()
            )


        return Variable(
            self.name,
            self.value
        )





    # ==================================
    # Tipo de dato
    # ==================================

    def get_type(
        self
    ):

        return type(
            self.value
        ).__name__





    # ==================================
    # Representación
    # ==================================

    def __repr__(
        self
    ):

        return (
            f"{self.name} = {self.value}"
        )