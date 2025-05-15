#Encriptado

# Cifrado César.
text = input("Ingresa tu mensaje: ")
cipher = ''
for char in text:
    if not char.isalpha():
        continue
    char = char.upper()
    code = ord(char) + 1
    if code > ord('Z'):
        code = ord('A')
    cipher += chr(code)

print(cipher)

"""
📊 Explicación línea por línea

1️⃣ Pedir al usuario un mensaje

text = input("Ingresa tu mensaje: ")
👉 El programa pide al usuario que escriba un mensaje.

2️⃣ Inicializar una variable para el mensaje cifrado

cipher = ''
👉 cipher es una cadena vacía que almacenará el mensaje cifrado.

3️⃣ Recorrer cada carácter del texto

for char in text:
👉 Se revisa cada letra en el mensaje ingresado por el usuario.

4️⃣ Ignorar caracteres que no sean letras

if not char.isalpha():
    continue
👉 Si el carácter NO es una letra (como un número o un símbolo), lo ignora.
Ejemplo: Si ingresas "HOLA 123", los números no se cifran.

5️⃣ Convertir la letra a mayúscula

char = char.upper()
👉 Convierte todas las letras a mayúsculas para simplificar el cifrado.
Ejemplo: "hola" → "HOLA"

6️⃣ Convertir la letra en su código ASCII y sumarle 1

code = ord(char) + 1
👉 ord(char) obtiene el código ASCII de la letra y le suma 1.

🔹 Ejemplo:

'A' → 65, 'B' → 66, etc.
Si la letra es 'A' (65), se convierte en 'B' (66).

7️⃣ Manejar el caso especial de la 'Z'

if code > ord('Z'):
    code = ord('A')
👉 Si el código supera la 'Z' (90 en ASCII), vuelve a la 'A' (65).

🔹 Ejemplo:

'Z' (90) + 1 = 91 (fuera del alfabeto).
Se reinicia a 'A' (65).

8️⃣ Convertir el código de nuevo a una letra

cipher += chr(code)
👉 chr(code) convierte el número ASCII de vuelta a una letra y la agrega al mensaje cifrado.

9️⃣ Imprimir el resultado

print(cipher)
👉 Muestra el mensaje cifrado.

📢 Ejemplo de uso
Entrada:

Ingresa tu mensaje: Hola Mundo!
Paso a paso (Cifrado)
Letra	ASCII	+1	Nueva Letra
H (72)	73	I	
O (79)	80	P	
L (76)	77	M	
A (65)	66	B	
M (77)	78	N	
U (85)	86	V	
N (78)	79	O	
D (68)	69	E	
O (79)	80	P	
Salida:

IPMBNVOEP
🔹 Nota: Los espacios y símbolos como ! se ignoran.

"""
# Cifrado César - descifrando un mensaje.
cipher = input('Ingresa tu criptograma: ')
text = ''
for char in cipher:
    if not char.isalpha():
        continue
    char = char.upper()
    code = ord(char) - 1
    if code < ord('A'):
        code = ord('Z')
    text += chr(code)

print(text)

#Procesador de Números.

line = input("Ingresa una línea de números, sepáralos con espacios: ")
strings = line.split()
total = 0
try:
    for substraer in strings:
        total = total + float(substraer)
    print("El total es:", total)
except:
    print(substraer, "no es un numero.")
    