class Lista:


    def __init__(
        self,
        name
    ):

        self.name = name

        self.items = []





    # ==================================
    # Agregar elemento
    # ==================================

    def add(
        self,
        value
    ):

        self.items.append(
            value
        )





    # ==================================
    # Eliminar elemento
    # ==================================

    def remove(
        self,
        value
    ):

        if value in self.items:

            self.items.remove(
                value
            )

        else:

            print(
                f"Error: {value} no existe en la lista {self.name}"
            )





    # ==================================
    # Obtener elemento
    # ==================================

    def get(
        self,
        index
    ):

        if index < 0 or index >= len(self.items):

            print(
                "Error: índice fuera de rango"
            )

            return None


        return self.items[index]





    # ==================================
    # Cambiar elemento
    # ==================================

    def set(
        self,
        index,
        value
    ):

        if index < 0 or index >= len(self.items):

            print(
                "Error: índice fuera de rango"
            )

            return


        self.items[index] = value





    # ==================================
    # Tamaño
    # ==================================

    def size(
        self
    ):

        return len(
            self.items
        )





    # ==================================
    # Limpiar lista
    # ==================================

    def clear(
        self
    ):

        self.items.clear()





    # ==================================
    # Buscar elemento
    # ==================================

    def contains(
        self,
        value
    ):

        return value in self.items





    # ==================================
    # Copiar lista
    # ==================================

    def copy(
        self
    ):

        nueva_lista = Lista(
            self.name
        )


        nueva_lista.items = self.items.copy()


        return nueva_lista





    # ==================================
    # Obtener lista completa
    # ==================================

    def get_items(
        self
    ):

        return self.items





    # ==================================
    # Mostrar
    # ==================================

    def __repr__(
        self
    ):

        return (
            f"{self.name} = {self.items}"
        )