from models.variable import Variable


class Interpreter:


    def __init__(self):

        self.variables = {}

        self.functions = {}

        self.return_value = None

        self.break_flag = False

        self.continue_flag = False





    # ==================================
    # Obtener valor
    # ==================================

    def get_value(self, value):


        if not isinstance(value, str):

            return value




        # Entero

        try:

            return int(value)

        except:

            pass




        # Decimal

        try:

            return float(value)

        except:

            pass





        # Texto con comillas

        if (
            value.startswith('"')
            and value.endswith('"')
        ):

            return value[1:-1]







        # Variable existente

        if value in self.variables:


            return (
                self.variables[value]
                .get_value()
            )






        # Si no existe como variable,
        # se considera texto

        return value







    # ==================================
    # Evaluar condición
    # ==================================

    def evaluate_condition(self, condition):


        if len(condition) < 3:

            return False



        left = self.get_value(
            condition[0]
        )


        operator = condition[1]


        right = self.get_value(
            condition[2]
        )





        if operator == ">":

            return left > right


        elif operator == "<":

            return left < right


        elif operator == "==":

            return left == right


        elif operator == ">=":

            return left >= right


        elif operator == "<=":

            return left <= right


        elif operator == "!=":

            return left != right



        return False







    # ==================================
    # Ejecutar instrucciones
    # ==================================

    def execute(self, commands):


        for command in commands:




            # ==========================
            # RETURN
            # ==========================

            if command.command == "RETURN":


                self.return_value = self.get_value(
                    command.args[0]
                )


                return








            # ==========================
            # BREAK
            # ==========================

            elif command.command == "BREAK":


                self.break_flag = True


                return








            # ==========================
            # CONTINUE
            # ==========================

            elif command.command == "CONTINUE":


                self.continue_flag = True


                return








            # ==========================
            # CREATE
            # ==========================

            elif command.command == "CREATE":


                name = command.args[0]


                value = self.get_value(
                    command.args[1]
                )


                self.variables[name] = Variable(
                    name,
                    value
                )









            # ==========================
            # COPY
            # ==========================

            elif command.command == "CREATE_COPY":


                new = command.args[0]

                old = command.args[1]



                if old in self.variables:


                    value = (
                        self.variables[old]
                        .get_value()
                    )


                    self.variables[new] = Variable(
                        new,
                        value
                    )


                else:


                    print(
                        f"Error: {old} no existe"
                    )









            # ==========================
            # FUNCTION
            # ==========================

            elif command.command == "FUNCTION":


                name = command.args[0]


                self.functions[name] = command.body









            # ==========================
            # CALL FUNCTION
            # ==========================

            elif command.command == "CALL":


                name = command.args[0]



                if name not in self.functions:


                    print(
                        f"Error: función {name} no existe"
                    )

                    continue





                previous_return = self.return_value


                self.return_value = None



                self.execute(
                    self.functions[name]
                )



                previous_return = self.return_value



                self.return_value = previous_return







            # ==========================
            # OPERACIONES
            # ==========================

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
                        f"Error: {name} no existe"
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









            # ==========================
            # IF
            # ==========================

            elif command.command == "IF":



                if self.evaluate_condition(
                    command.args
                ):


                    self.execute(
                        command.body
                    )


                else:


                    executed = False



                    for item in command.else_if:


                        if self.evaluate_condition(
                            item["condition"]
                        ):


                            self.execute(
                                item["body"]
                            )


                            executed = True

                            break





                    if not executed:


                        self.execute(
                            command.else_body
                        )









            # ==========================
            # WHILE
            # ==========================

            elif command.command == "WHILE":



                while self.evaluate_condition(
                    command.args
                ):


                    self.break_flag = False

                    self.continue_flag = False



                    self.execute(
                        command.body
                    )



                    if self.break_flag:


                        self.break_flag = False

                        break




                    if self.continue_flag:


                        self.continue_flag = False

                        continue







            # ==========================
            # PRINT
            # ==========================

            elif command.command == "PRINT":


                print(
                    self.get_value(
                        command.args[0]
                    )
                )









            # ==========================
            # INPUT
            # ==========================

            elif command.command == "INPUT":


                name = command.args[0]


                value = input("> ")



                try:

                    value = int(value)


                except:


                    try:

                        value = float(value)


                    except:

                        pass





                if name in self.variables:


                    self.variables[name].set_value(
                        value
                    )


                else:


                    self.variables[name] = Variable(
                        name,
                        value
                    )