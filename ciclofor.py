#Estudiemos el for

"""

for i in range(100):
    # do_something()
    pass
    
Existen algunos elementos nuevos. Déjanos contarte sobre ellos:

la palabra reservada for abre el bucle for; nota - No hay condición después de eso; no tienes que pensar en las condiciones, 
ya que se verifican internamente, sin ninguna intervención.
cualquier variable después de la palabra reservada for es la variable de control del bucle; cuenta los giros del bucle y 
lo hace automáticamente.
la palabra reservada in introduce un elemento de sintaxis que describe el rango de valores posibles que se asignan a la 
variable de control.
la función range() (esta es una función muy especial) es responsable de generar todos los valores deseados de la variable 
de control; en nuestro ejemplo, la función creará (incluso podemos decir que alimentará el bucle con) valores subsiguientes 
del siguiente conjunto: 0, 1, 2 .. 97, 98, 99; nota: en este caso, la función range() comienza su trabajo desde 0 y lo finaliza 
un paso (un número entero) antes del valor de su argumento.
nota la palabra clave pass dentro del cuerpo del bucle - no hace nada en absoluto; es una instrucción vacía - la colocamos 
aquí porque la sintaxis del bucle for exige al menos una instrucción dentro del cuerpo (por cierto - if, elif, else y 
while expresan lo mismo).

La invocación de la función range() puede estar equipada con dos argumentos, no solo uno:


for i in range(2, 8):
    print("El valor de i es", i)
 
En este caso, el primer argumento determina el valor inicial (primero) de la variable de control.


El último argumento muestra el primer valor que no se asignará a la variable de control.

Nota: la función range() solo acepta enteros como argumentos y genera secuencias de enteros.

¿Puedes adivinar la output del programa? Ejecútalo para comprobar si ahora también estabas en lo cierto.

El primer valor mostrado es 2 (tomado del primer argumento de range()).

El último es 7 (aunque el segundo argumento de range() es 8).
"""

power = 1  # Inicializamos power con 1 (equivalente a 2^0)
for expo in range(16):  # Iteramos expo desde 0 hasta 15
    print("2 a la potencia de", expo, "es", power)  # Imprimimos el resultado
    power *= 2  # Multiplicamos power por 2 en cada iteración (aumentando la potencia)

cuenta = 1
for miss in range (1, 6):
    print(miss, "Missisipi")
    if miss == 5:
        print("Listos, allá voy!")

for i in range(2, 8):
    print("El valor de i es", i)

for ch in "john.smith@pythoninstitute.org":
    if ch == "@":
        break
    print(ch, end="")

print()

for digit in "0165031806510":
    if digit == "0":
        print("x", end="")
        continue
    print(digit, end="")