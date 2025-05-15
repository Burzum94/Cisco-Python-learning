import numpy as np
import matplotlib.pyplot as plt

# Función para calcular el crecimiento del ahorro con interés compuesto
def calcular_interes_compuesto(ahorro_mensual, tasa_anual, tiempo_anios):
    tasa_mensual = tasa_anual / 12 / 100  # Convertir tasa anual a mensual y en decimal
    meses = tiempo_anios * 12  # Total de meses
    saldo = 0
    historial = []  # Lista para guardar el saldo mes a mes

    for mes in range(1, meses + 1):
        saldo = (saldo + ahorro_mensual) * (1 + tasa_mensual)
        historial.append(saldo)

    return historial

# Solicitar datos al usuario
ahorro_mensual = float(input("Ingrese el monto mensual que va a ahorrar: "))
tasa_anual = float(input("Ingrese la tasa de interés anual (%): "))
tiempo_anios = int(input("Ingrese el número de años que planea ahorrar: "))

# Calcular el crecimiento del ahorro
historial_ahorro = calcular_interes_compuesto(ahorro_mensual, tasa_anual, tiempo_anios)
print(historial_ahorro)

"""
# Crear la gráfica
meses = np.arange(1, tiempo_anios * 12 + 1)
plt.figure(figsize=(10, 5))
plt.plot(meses, historial_ahorro, marker='o', linestyle='-', color='b', label="Saldo acumulado")
plt.xlabel("Meses")
plt.ylabel("Saldo ($)")
plt.title("Crecimiento del ahorro con interés compuesto")
plt.legend()
plt.grid(True)
plt.show()"
"""
