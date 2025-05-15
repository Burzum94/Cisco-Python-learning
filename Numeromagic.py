#Numero mágico 

secret_number = 777

print(
"""
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")

# Introduce el número.
numofmago = 10
number = int(input("Introduce un número del 1 al 10 o escribe 0 para detener: "))

while number != 0 and 1 <= number <= 10:
    # Verificar si el número es el mismo.

    #if number > 10: 
       # print("Has introducido un numero mayor a 10, verifique!!")
    if number == numofmago:
        print("¡Ja, ja! ¿Usaste magia negra? ¡Lo has adivinado!")
    else:
        # Incrementar el contador de números pares even_numbers.
        print("¡Ja, ja! ¡Estás atrapado en mi bucle, verifica que tu numero es del 1 al 10!")
    
    # Leer el siguiente número.
    number = int(input("Introduce un número del 1 al 10 o escribe 0 para detener: "))

print("Eres libre. El juego ha finalizado")