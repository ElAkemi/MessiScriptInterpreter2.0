import sys

from lexer import tokenize
from parser import parse
from interpreter import Interpreter


def main():

    if len(sys.argv) < 2:
        print("Uso: python main.py archivo.messi")
        return

    path = sys.argv[1]

    try:

        with open(path, "r", encoding="utf-8") as file:
            code = file.read()

        # ======================
        # Lexer
        # ======================

        tokens = tokenize(code)

        print("===== TOKENS =====")

        for token in tokens:
            print(token)

        # ======================
        # Parser
        # ======================

        instructions = parse(tokens)

        print("\n===== INSTRUCCIONES =====")

        for instruction in instructions:
            print(instruction)

        # ======================
        # Interpreter
        # ======================

        print("\n===== EJECUCIÓN =====")

        interpreter = Interpreter()
        interpreter.execute(instructions)

    except FileNotFoundError:

        print(
            f"Error: no se encontró el archivo {path}"
        )

    except Exception as e:

        print(
            f"Error ejecutando MessiScript: {e}"
        )


if __name__ == "__main__":
    main()