# MessiScript

***MessiScript*** es un lenguaje de programación esotérico inspirado en Brainfuck y Shakespeare Programming Language (SPL), donde cada instrucción representa una jugada de Messi.

Este proyecto implementa un intérprete escrito en Python capaz de analizar y ejecutar programas escritos en MessiScript.

# MessiScriptInterpreter 2.0

Intérprete de MessiScript desarrollado en Python.

La versión 2.0 amplía el lenguaje original agregando características de lenguajes de programación tradicionales:

- Variables.
- Copia de variables.
- Operaciones matemáticas.
- Condiciones.
- Ciclos.
- Funciones.
- Retornos.
- Control de flujo.
- Entrada de usuario.
- Cadenas de texto.

---

# Instalación

Es necesario tener instalado Python.

Puedes descargarlo desde:

https://www.python.org/

Luego descarga el proyecto y abre una terminal dentro de la carpeta del intérprete.

Ejecuta un archivo MessiScript utilizando:

```bash
python main.py archivo.messi
```

Ejemplo:

```bash
python main.py ejemplos/prueba_completa.messi
```

---

# Sintaxis básica

Todo programa MessiScript comienza con:

```
la agarra messi
```

y termina con:

```
¡gol!
```

Las instrucciones se ejecutan de manera secuencial.

Ejemplo:

```
la agarra messi

crea messi goles = 10

juega messi goles

¡gol!
```

Salida:

```
10
```

---

# Variables

Las variables se crean utilizando:

```
crea messi nombre = valor
```

Ejemplo:

```
crea messi goles = 10

juega messi goles
```

Salida:

```
10
```

También se pueden copiar variables:

```
crea messi copia = goles
```

Esto crea una nueva variable con el mismo valor de otra existente.

---

# Tipos de valores

MessiScript soporta:

## Números enteros

Ejemplo:

```
crea messi numero = 20
```

## Números decimales

Ejemplo:

```
crea messi precio = 5.5
```

## Texto

Ejemplo:

```
crea messi frase = "gol de messi"

juega messi frase
```

Salida:

```
gol de messi
```

---

# Operaciones matemáticas

MessiScript cuenta con cuatro operaciones:

## Suma

Sintaxis:

```
suma messi variable valor
```

Ejemplo:

```
crea messi goles = 10

suma messi goles 5

juega messi goles
```

Salida:

```
15
```

---

## Resta

Sintaxis:

```
resta messi variable valor
```

Ejemplo:

```
resta messi goles 3
```

---

## Multiplicación

Sintaxis:

```
chuta messi variable valor
```

Ejemplo:

```
chuta messi goles 2
```

---

## División

Sintaxis:

```
pase messi variable valor
```

Ejemplo:

```
pase messi goles 4
```

---

# Condicionales

MessiScript permite ejecutar código dependiendo de una condición.

Sintaxis:

```
si messi condición

...

fin si messi
```

Ejemplo:

```
si messi goles > 5

juega messi goles

fin si messi
```

Operadores disponibles:

```
>
<
==
>=
<=
!=
```

---

# Else If y Else

MessiScript soporta alternativas utilizando:

## Else if

```
pero si messi condición
```

## Else

```
pero messi
```

Ejemplo:

```
si messi goles > 100

crea messi resultado = 1

pero si messi goles > 10

crea messi resultado = 2

pero messi

crea messi resultado = 3

fin si messi
```

---

# Ciclos

MessiScript permite crear ciclos mientras una condición sea verdadera.

Sintaxis:

```
mientras messi condición

...

fin mientras messi
```

Ejemplo:

```
crea messi contador = 0

mientras messi contador < 5

juega messi contador

suma messi contador 1

fin mientras messi
```

Salida:

```
0
1
2
3
4
```

---

# Control de ciclos

## Break

Permite detener un ciclo.

Sintaxis:

```
para messi
```

Ejemplo:

```
si messi contador == 5

para messi

fin si messi
```

---

## Continue

Permite saltar a la siguiente iteración.

Sintaxis:

```
sigue messi
```

Ejemplo:

```
si messi numero == 3

sigue messi

fin si messi
```

---

# Funciones

MessiScript permite crear funciones.

Crear función:

```
crea jugada messi nombre
```

Finalizar función:

```
termina jugada messi
```

Ejemplo:

```
crea jugada messi golazo

suma messi goles 10

juega messi goles

termina jugada messi
```

Ejecutar una función:

```
ejecuta jugada messi golazo
```

---

# Retornos

Las funciones pueden devolver valores usando:

```
devuelve messi valor
```

El intérprete almacena el valor retornado.

---

# Entrada de usuario

MessiScript permite recibir datos del usuario.

Sintaxis:

```
pregunta messi variable
```

Ejemplo:

```
crea messi edad = 0

pregunta messi edad

juega messi edad
```

El usuario ingresa un número y este se guarda en la variable.

---

# Valores Messi

MessiScript permite crear valores usando frases.

Las palabras modifican el valor inicial.

## Sustantivos

Los sustantivos suman 1.

Ejemplo:

```
gol
```

Resultado:

```
+1
```

---

## Adjetivos

Los adjetivos multiplican el valor por 2.

Ejemplo:

```
gran gol
```

Resultado:

```
(valor + 1) * 2
```

---

## Fútbol

La palabra:

```
fútbol
```

cambia el signo del valor.

Ejemplo:

```
fútbol gol
```

Resultado:

```
-1
```

---

# Arquitectura del proyecto

La estructura del intérprete es:

```
MessiScriptInterpreter2.0

│
├── main.py
│
├── parser.py
│
├── interpreter.py
│
├── commands.py
│
├── words.py
│
├── models
│   ├── instruction.py
│   └── variable.py
│
└── ejemplos
    └── prueba_completa.messi
```

---

# Ejemplo completo

```
la agarra messi

crea messi goles = 10

suma messi goles 5

si messi goles > 10

juega messi goles

pero messi

juega messi goles

fin si messi

crea jugada messi golazo

suma messi goles 10

juega messi goles

termina jugada messi

ejecuta jugada messi golazo

¡gol!
```

Salida:

```
15
25
```

---

# Créditos

Proyecto basado en la idea original de MessiScript.

Intérprete desarrollado en Python como proyecto de implementación de lenguajes.