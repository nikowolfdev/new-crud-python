import time

# 1. PREPARACIÓN DE DATOS (Semana 2 - Arreglos)
tamaño = 10000000  # 10 millones de datos
print(f"Generando arreglo de {tamaño} números... espera un poco.")
datos = list(range(tamaño))  # Lista ordenada del 0 al 9,999,999
objetivo = tamaño - 1  # Buscaremos el ÚLTIMO número (El peor caso)

# 2. COMPETIDOR A: Búsqueda Lineal O(n) (La fuerza bruta)
inicio = time.time()
for numero in datos:
    if numero == objetivo:
        break
fin = time.time()
print(f"🐢 Búsqueda Lineal O(n) tardó: {fin - inicio:.6f} segundos")

# 3. COMPETIDOR B: Búsqueda Binaria O(log n) (Divide y Vencerás)
inicio = time.time()
izquierda, derecha = 0, len(datos) - 1
while izquierda <= derecha:
    medio = (izquierda + derecha) // 2
    if datos[medio] == objetivo:
        break
    elif datos[medio] < objetivo:
        izquierda = medio + 1
    else:
        derecha = medio - 1
fin = time.time()
print(f"🚀 Búsqueda Binaria O(log n) tardó: {fin - inicio:.6f} segundos")