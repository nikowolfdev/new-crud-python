class NodoTarea:
    """Clase que representa un nodo individual (tarea) en la memoria."""
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.completada = False  # El estado inicial de la tarea es pendiente
        self.siguiente = None    # Puntero al siguiente nodo

class AgendaEnlazada:
    """Clase que gestiona la estructura de la lista enlazada simple."""
    def __init__(self):
        self.cabeza = None  # Inicializa la estructura vacía

    def agregar_tarea(self, nombre, descripcion):
        """Operación INSERTAR: Agrega un nodo al final de la lista."""
        nuevo_nodo = NodoTarea(nombre, descripcion)
        
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            nodo_actual = self.cabeza
            while nodo_actual.siguiente is not None:
                nodo_actual = nodo_actual.siguiente
            nodo_actual.siguiente = nuevo_nodo
        print(f"[+] Nueva tarea registrada: '{nombre}'.")

    def marcar_completada(self, nombre):
        """Operación BÚSQUEDA: Recorre la lista y actualiza un atributo."""
        nodo_actual = self.cabeza
        while nodo_actual is not None:
            if nodo_actual.nombre == nombre:
                nodo_actual.completada = True
                print(f"[✓] La tarea '{nombre}' ha sido completada.")
                return True
            nodo_actual = nodo_actual.siguiente
        
        print(f"[!] Error: Tarea '{nombre}' no encontrada.")
        return False

    def eliminar_tarea(self, nombre):
        """Operación ELIMINAR: Modifica punteros para remover un nodo."""
        nodo_actual = self.cabeza
        nodo_anterior = None

        while nodo_actual is not None:
            if nodo_actual.nombre == nombre:
                if nodo_anterior is not None:
                    # Se modifica el puntero para saltar el nodo actual
                    nodo_anterior.siguiente = nodo_actual.siguiente
                else:
                    # Si el nodo a eliminar es la cabeza, se reasigna
                    self.cabeza = nodo_actual.siguiente
                print(f"[-] Tarea '{nombre}' eliminada de la agenda.")
                return True
            nodo_anterior = nodo_actual
            nodo_actual = nodo_actual.siguiente
            
        print(f"[!] Error: Tarea '{nombre}' no encontrada para eliminación.")
        return False

    def mostrar_agenda(self):
        """Operación RECORRIDO: Despliega todos los elementos de la estructura."""
        print("\n--- AGENDA DEL DEPARTAMENTO DE ROBÓTICA APLICADA E IA ---")
        nodo_actual = self.cabeza
        if nodo_actual is None:
            print("  La agenda está vacía.")
            return

        while nodo_actual is not None:
            estado = "COMPLETADA" if nodo_actual.completada else "PENDIENTE"
            print(f"[{estado}] {nodo_actual.nombre}: {nodo_actual.descripcion}")
            nodo_actual = nodo_actual.siguiente
        print("---------------------------------------------------------\n")

# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    # Instanciamos la lista enlazada
    agenda = AgendaEnlazada()

    # 1. Ejecución de operación insertar (Enfoque en IA y Robótica)
    agenda.agregar_tarea("Entrenar Red Neuronal", "Ajustar hiperparámetros del modelo de visión computacional.")
    agenda.agregar_tarea("Calibrar Sensores LIDAR", "Sincronizar telemetría para navegación autónoma.")
    agenda.agregar_tarea("Optimizar Algoritmo", "Refactorizar código de Machine Learning para reducir latencia.")

    agenda.mostrar_agenda()

    # 2. Ejecución de búsqueda y actualización
    agenda.marcar_completada("Calibrar Sensores LIDAR")
    
    # 3. Ejecución de operación eliminar
    agenda.eliminar_tarea("Optimizar Algoritmo")

    # Mostrar resultado final tras las operaciones
    agenda.mostrar_agenda()