"""
voy a crear una cola queues para atencion al cliente
"""

from collections import deque

cola = deque()

while True:
    nombre = input("Clientes(o fin para finalizar): ")
    if nombre.lower() == "fin":
        break
    cola.append(nombre)

print ("\nAtendiendo Clientes...")

while cola:
    cliente = cola.popleft()
    print(f"Atendiendo a {cliente}...")

print ("Todos los clientes han sido atendidos")
