class NodoReserva:
    """
    Representa una reserva individual dentro de la base de datos.
    Contiene la información y los punteros a sus hijos.
    """
    def __init__(self, numero_reserva, nombre_pasajero):
        self.numero_reserva = numero_reserva
        self.nombre_pasajero = nombre_pasajero
        self.izq = None  # Puntero al hijo izquierdo (menores)
        self.der = None  # Puntero al hijo derecho (mayores)

class SistemaReservasBST:
    """
    Estructura principal del Árbol Binario de Búsqueda.
    """
    def __init__(self):
        self.raiz = None

    def insertar(self, numero_reserva, nombre_pasajero):
        """Inicia la operación de inserción en la base de datos."""
        if self.raiz is None:
            self.raiz = NodoReserva(numero_reserva, nombre_pasajero)
        else:
            self._insertar_recursivo(self.raiz, numero_reserva, nombre_pasajero)

    def _insertar_recursivo(self, nodo_actual, numero_reserva, nombre_pasajero):
        """Lógica interna para ubicar la reserva según la regla del ABB."""
        if numero_reserva < nodo_actual.numero_reserva:
            if nodo_actual.izq is None:
                nodo_actual.izq = NodoReserva(numero_reserva, nombre_pasajero)
            else:
                self._insertar_recursivo(nodo_actual.izq, numero_reserva, nombre_pasajero)
        elif numero_reserva > nodo_actual.numero_reserva:
            if nodo_actual.der is None:
                nodo_actual.der = NodoReserva(numero_reserva, nombre_pasajero)
            else:
                self._insertar_recursivo(nodo_actual.der, numero_reserva, nombre_pasajero)
        else:
            print(f"[!] Error: La reserva N° {numero_reserva} ya se encuentra registrada.")

    def buscar(self, numero_reserva):
        """Busca una reserva en tiempo logarítmico O(log n)."""
        return self._buscar_recursivo(self.raiz, numero_reserva)

    def _buscar_recursivo(self, nodo_actual, numero_reserva):
        # Caso base: no se encontró o el árbol está vacío
        if nodo_actual is None:
            return None
        # Se encontró la reserva
        if nodo_actual.numero_reserva == numero_reserva:
            return nodo_actual.nombre_pasajero
        # Si el número buscado es menor, buscar en la rama izquierda
        if numero_reserva < nodo_actual.numero_reserva:
            return self._buscar_recursivo(nodo_actual.izq, numero_reserva)
        # Si es mayor, buscar en la rama derecha
        return self._buscar_recursivo(nodo_actual.der, numero_reserva)

    def mostrar_inorden(self):
        """Recorre el árbol para mostrar los datos ordenados."""
        print("\n--- BASE DE DATOS DE RESERVAS (Ordenadas por N°) ---")
        self._inorden_recursivo(self.raiz)
        print("----------------------------------------------------")

    def _inorden_recursivo(self, nodo_actual):
        if nodo_actual is not None:
            self._inorden_recursivo(nodo_actual.izq)
            print(f"Reserva N°: {nodo_actual.numero_reserva} | Pasajero: {nodo_actual.nombre_pasajero}")
            self._inorden_recursivo(nodo_actual.der)


# --- EJECUCIÓN Y PRUEBA DEL SISTEMA ---
if __name__ == "__main__":
    vuelos = SistemaReservasBST()
    
    # 1. Poblar la base de datos (Inserción)
    vuelos.insertar(502, "Ana Silva")
    vuelos.insertar(305, "Carlos Gomez")
    vuelos.insertar(710, "Maria Lopez")
    vuelos.insertar(102, "Pedro Pascal")
    vuelos.insertar(400, "Luisa Lane")
    
    # 2. Exportar datos (Recorrido In-orden)
    vuelos.mostrar_inorden()
    
    # 3. Consulta específica (Búsqueda)
    busqueda = 305
    resultado = vuelos.buscar(busqueda)
    
    if resultado:
        print(f"\n[+] Búsqueda Exitosa: La reserva {busqueda} corresponde a {resultado}.")
    else:
        print(f"\n[-] Falla de Búsqueda: Reserva {busqueda} no existe en el sistema.")