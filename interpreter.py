from models.variable import Variable


class Interpreter:


    def __init__(self):

        self.variables = {}





    # Obtener valor de número o variable

    def get_value(self, value):

        try:

            return int(value)

        except:

            pass



        if value in self.variables:

            return self.variables[value].get_value()



        print(
            f"Error: la variable {value} no existe"
        )

        return 0







    def evaluate_condition(self, condition):

        variable = condition[0]
        operator = condition[1]

        value = self.get_value(
            condition[2]
        )



        if variable not in self.variables:

            print(
                f"Error: la variable {variable} no existe"
            )

            return False



        current_value = (
            self.variables[variable].get_value()
        )



        if operator == ">":

            return current_value > value


        elif operator == "<":

            return current_value < value


        elif operator == "==":

            return current_value == value


        elif operator == ">=":

            return current_value >= value


        elif operator == "<=":

            return current_value <= value


        elif operator == "!=":

            return current_value != value



        print(
            f"Operador desconocido: {operator}"
        )

        return False







    def execute(self, commands):


        for command in commands:



            # ======================
            # Crear variable
            # ======================

            if command.command == "CREATE":


                name = command.args[0]

                value = command.args[1]



                self.variables[name] = Variable(
                    name,
                    value
                )







            # ======================
            # Copiar variable
            # ======================

            elif command.command == "CREATE_COPY":


                new_name = command.args[0]

                old_name = command.args[1]



                if old_name in self.variables:


                    value = (
                        self.variables[old_name]
                        .get_value()
                    )



                    self.variables[new_name] = Variable(
                        new_name,
                        value
                    )


                else:


                    print(
                        f"Error: la variable {old_name} no existe"
                    )








            # ======================
            # Operaciones
            # ======================

            elif command.command in [
                "ADD",
                "SUBTRACT",
                "MULTIPLY",
                "DIVIDE"
            ]:


                name = command.args[0]


                value = self.get_value(
                    command.args[1]
                )



                if name not in self.variables:


                    print(
                        f"Error: la variable {name} no existe"
                    )

                    continue





                variable = self.variables[name]



                if command.command == "ADD":

                    variable.add(value)



                elif command.command == "SUBTRACT":

                    variable.subtract(value)



                elif command.command == "MULTIPLY":

                    variable.multiply(value)



                elif command.command == "DIVIDE":

                    variable.divide(value)









            # ======================
            # IF / ELSE IF / ELSE
            # ======================

            elif command.command == "IF":


                executed = False



                if self.evaluate_condition(
                    command.args
                ):


                    self.execute(
                        command.body
                    )


                    executed = True





                if not executed:


                    for else_if in command.else_if:


                        if self.evaluate_condition(
                            else_if["condition"]
                        ):


                            self.execute(
                                else_if["body"]
                            )


                            executed = True

                            break






                if not executed:


                    self.execute(
                        command.else_body
                    )









            # ======================
            # WHILE
            # ======================

            elif command.command == "WHILE":


                while self.evaluate_condition(
                    command.args
                ):


                    self.execute(
                        command.body
                    )









            # ======================
            # PRINT
            # ======================

            elif command.command == "PRINT":


                name = command.args[0]



                if name in self.variables:


                    print(
                        self.variables[name].get_value()
                    )


                else:


                    print(
                        f"Error: la variable {name} no existe"
                    )









            # ======================
            # INPUT
            # ======================

            elif command.command == "INPUT":


                name = command.args[0]


                value = input("> ")



                try:

                    value = int(value)


                except:


                    print(
                        "Error: se esperaba un número"
                    )

                    continue





                if name in self.variables:


                    self.variables[name].set_value(
                        value
                    )


                else:


                    self.variables[name] = Variable(
                        name,
                        value
                    )