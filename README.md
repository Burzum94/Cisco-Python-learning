# 🐍 Cisco Networking Academy — Advanced Python Learning Repository

> **Repositorio oficial de código, algoritmos y proyectos del curso de Python de Cisco Networking Academy & OpenEDG Python Institute.**

---

## 📌 Acerca del Repositorio

Este repositorio contiene la implementación completa, ejercicios resueltos y algoritmos desarrollados durante el programa de formación técnica en **Python (Python Essentials 1 & 2 / PCAP: Programming Essentials in Python)** dictado por **Cisco Networking Academy** en alianza con el **OpenEDG Python Institute**.

El contenido abarca desde el control de flujo estructurado hasta el desarrollo de **algoritmos de procesamiento de cadenas, validación de estructuras alfanuméricas, transposición de caracteres, simuladores matriciales LED, gestión defensiva de excepciones y arquitectura modular con PIP**.

---

## 📂 Estructura y Catálogo de Scripts

A continuación se detalla la organización de los archivos fuente almacenados en el repositorio:

| Archivo | Categoría / Tema | Descripción Técnica |
| :--- | :--- | :--- |
| 🏦 **`ValidadorIBAN.py`** | Algoritmos / Validación | Validador del estándar alfanumérico internacional mediante reordenamiento y cálculo del módulo 97. |
| 📟 **`DisplayLED.py`** | Matriziación ASCII | Convertidor de números a patrones gráficos de 7 segmentos estilo display digital LED. |
| 🔐 **`Encriptado.py`** | Algoritmos de Texto | Implementación del algoritmo de sustitución por desplazamiento alfabético. |
| ✨ **`Numeromagic.py`** | Algoritmos | Calculador del *Dígito de la Vida* mediante reducción numérica iterativa. |
| 💰 **`Interescompuesto.py`** | Matemática Financiera | Cálculo de rendimiento financiero compuesto con iteración de periodos y tasas. |
| 📦 **`UsandoPIP.py` / `Prueba2PIP.py`** | Ecosistema / Entorno | Gestión de paquetes externos PyPI, verificación de versiones e integración con el CLI. |
| 🧩 **`module.py` / `Modulo1.py`** | Arquitectura Modular | Creación, estructuración e importación de módulos personalizados en Python. |
| 🔤 **`Cadenas.py` / `Compararcadenas.py`** | Manipulación de Textos | Operaciones avanzadas con cadenas inmutables, ordenamiento lexicográfico y comparación Unicode. |
| ✂️ **`Ejemplosplit.py`** | Parsing de Datos | Tokenización de cadenas mediante `.split()`, compresión de espacios y formateo. |
| 🛡️ **`Excepciones.py`** | Control de Errores | Manejo defensivo de errores con bloques `try`, `except`, `else`, `finally` y `raise`. |
| 🧹 **`devoradordevocales.py`** | Filtrado de Datos | Algoritmo de extracción y supresión de caracteres en cadenas en tiempo real. |
| 🔄 **`While.py` / `ciclofor.py`** | Control de Flujo | Control de bucles condicionales e iteraciones sobre rangos numéricos y colecciones. |
| 🛑 **`Breakycontinue.py`** | Control de Bucles | Salto de iteraciones (`continue`) y ruptura controlada de ciclos (`break`). |
| ⚙️ **`funciones.py`** | Programación Funcional | Declaración de funciones, parámetros posicionales/nombrados y alcance de variables. |

---

## 💡 Proyectos y Algoritmos Destacados

<details open>
<summary><b>1. 🏦 Validador de Formatos Alfanuméricos (ValidadorIBAN.py)</b></summary>
<br>

> **Descripción:** Validación de estructura alfanumérica según estándares internacionales.
>
> **Lógica del Algoritmo:**
> 1. Remueve espacios y convierte la cadena a mayúsculas.
> 2. Valida la longitud y que la cadena contenga únicamente caracteres alfanuméricos.
> 3. Mueve los cuatro primeros caracteres al final de la cadena.
> 4. Convierte cada letra en sus dígitos ASCII equivalentes.
> 5. Aplica la operación del módulo 97. Si el residuo es exactamente `1`, la estructura es válida.

```python
# Algoritmo de verificación alfanumérica
codigo_input = input("Ingresa el código a validar: ").replace(" ", "").upper()

if not codigo_input.isalnum():
    print("❌ El código contiene caracteres no válidos.")
else:
    reordenado = codigo_input[4:] + codigo_input[:4]
    cadena_numerica = ""
    for ch in reordenado:
        if ch.isalpha():
            cadena_numerica += str(10 + ord(ch) - ord("A"))
        else:
            cadena_numerica += ch

    if int(cadena_numerica) % 97 == 1:
        print("✅ El código es VÁLIDO.")
    else:
        print("❌ El código es INVÁLIDO.")
```

</details>

<details>
<summary><b>2. 📟 Simulador de Display LED de 7 Segmentos (DisplayLED.py)</b></summary>
<br>

> **Descripción:** Convierte un número ingresado por el usuario en una representación gráfica ASCII imitando un reloj/display digital de siete segmentos.

```text
Entrada: 123

Salida:
  #  ###  ###
  #    #    #
  #  ###  ###
  #  #      #
  #  ###  ###
```

</details>

<details>
<summary><b>3. 🔐 Algoritmo de Sustitución por Desplazamiento (Encriptado.py)</b></summary>
<br>

> **Descripción:** Algoritmo de sustitución alfabética que desplaza cada letra un número fijo de posiciones en el abecedario, preservando mayúsculas y minúsculas.

```python
# Ejemplo de sustitución por desplazamiento alfabético
texto = input("Mensaje a procesar: ")
desplazamiento = int(input("Rango de desplazamiento (1-25): "))

resultado = ""
for char in texto:
    if char.isalpha():
        val = ord(char) + desplazamiento
        limite = ord("Z") if char.isupper() else ord("z")
        if val > limite:
            val -= 26
        resultado += chr(val)
    else:
        resultado += char

print(f"Resultado: {resultado}")
```

</details>

<details>
<summary><b>4. ✨ Algoritmo del Número Mágico / Dígito de la Vida (Numeromagic.py)</b></summary>
<br>

> **Descripción:** Reduce cualquier cifra numérica a un solo dígito sumando sus dígitos de forma recursiva hasta obtener un valor entre 1 y 9.

</details>

---

## 🛠️ Tecnologías y Estándares de Código

* **Lenguaje:** Python 3.10+
* **Plataforma Educativa:** Cisco Networking Academy / OpenEDG Python Institute
* **Estándar de Estilo:** PEP 8 (Nombres de variables legibles, type hints y comentarios descriptivos)
* **Control de Versiones:** Git & GitHub

---

## 🚀 Guía de Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone <https://github.com/Burzum94/Cisco-Python-learning>
cd Cisco-Python-learning
```

### 2. Ejecutar cualquier programa en la terminal
```bash
python ValidadorIBAN.py
py DisplayLED.py
```

---

## 📜 Certificación y Competencias Adquiridas

Al completar este plan de estudio con **Cisco Networking Academy**, se desarrollan las siguientes competencias técnicas:

- [x] Dominio de la sintaxis y semántica fundamental de Python.
- [x] Gestión de estructuras de datos (Listas, Tuplas, Diccionarios y Cadenas).
- [x] Construcción e importación de módulos reutilizables.
- [x] Administración de paquetes y bibliotecas desde PyPI usando `pip`.
- [x] Manejo robusto y defensivo de excepciones.
- [x] Desarrollo de algoritmos de lógica de programación complejos y resolución de problemas.

---

<p align="center">
  <sub>Desarrollado por <b>Gonzalo Lizcano</b> en el marco de la formación <b>Cisco Networking Academy</b> • 2026</sub>
</p>
