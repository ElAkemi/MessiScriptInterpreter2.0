# =====================================================
# MessiScript 2.1 - Lista de comandos del lenguaje
# =====================================================


# ==========================
# Programa
# ==========================

PROGRAM_START = "la agarra messi"
PROGRAM_END = "¡gol!"



# ==========================
# Variables
# ==========================

CREATE_VARIABLE = "crea messi"



# ==========================
# Listas
# ==========================

CREATE_LIST = "crea lista messi"
ADD_LIST = "mete messi"
PRINT_LIST = "muestra messi"



# ==========================
# Operaciones matemáticas
# ==========================

ADD = "suma messi"
SUBTRACT = "resta messi"
MULTIPLY = "chuta messi"
DIVIDE = "pase messi"



# ==========================
# Entrada / Salida
# ==========================

PRINT = "juega messi"
INPUT = "pregunta messi"



# ==========================
# Condicionales
# ==========================

IF_START = "si messi"
ELSE_IF = "pero si messi"
ELSE = "pero messi"
IF_END = "fin si messi"



# ==========================
# Ciclo WHILE
# ==========================

WHILE_START = "mientras messi"
WHILE_END = "fin mientras messi"



# ==========================
# Ciclo FOR
# ==========================

FOR_START = "para messi"
FOR_END = "fin para messi"



# ==========================
# Funciones
# ==========================

CREATE_FUNCTION = "crea jugada messi"
CALL_FUNCTION = "ejecuta jugada messi"
END_FUNCTION = "termina jugada messi"



# ==========================
# Retorno de funciones
# ==========================

RETURN = "devuelve messi"



# ==========================
# Control de flujo
# ==========================

BREAK = "rompe messi"
CONTINUE = "sigue messi"



# =====================================================
# Comandos reconocidos por el Lexer
# =====================================================

COMMAND_NAMES = [

    # Programa
    PROGRAM_START,
    PROGRAM_END,


    # Variables
    CREATE_VARIABLE,


    # Listas
    CREATE_LIST,
    ADD_LIST,
    PRINT_LIST,


    # Matemática
    ADD,
    SUBTRACT,
    MULTIPLY,
    DIVIDE,


    # Entrada / salida
    PRINT,
    INPUT,


    # Condicionales
    IF_START,
    ELSE_IF,
    ELSE,
    IF_END,


    # While
    WHILE_START,
    WHILE_END,


    # For
    FOR_START,
    FOR_END,


    # Funciones
    CREATE_FUNCTION,
    CALL_FUNCTION,
    END_FUNCTION,


    # Return
    RETURN,


    # Control
    BREAK,
    CONTINUE

]