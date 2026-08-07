class Variable:


    def __init__(self, name, value=0):

        self.name = name
        self.value = value




    def set_value(self, value):

        self.value = value





    def get_value(self):

        return self.value





    def add(self, value):

        self.value += value





    def subtract(self, value):

        self.value -= value





    def multiply(self, value):

        self.value *= value





    def divide(self, value):

        if value == 0:

            print(
                "Error: no se puede dividir entre cero"
            )

            return


        self.value //= value





    def copy(self):

        return Variable(
            self.name,
            self.value
        )





    def __repr__(self):

        return f"{self.name} = {self.value}"