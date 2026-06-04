class GestorTareas:
    def __init__(self):
        # Se inicializa la estructura subyacente (lista) vacía
        self.pila_tareas = []

    def agregar_tarea(self, tarea):
        """
        Operación PUSH: agrega una tarea a la cima de la pila
        """
        self.pila_tareas.append(tarea)
        print(f"[PUSH]: Nueva tarea asignada ---> '{tarea}'")

    def completar_tarea(self):
        """
        Operación POP: elimina y retorna la tarea del tope
        Maneja el caso de pila vacía
        """
        if self.esta_vacia():
            return "No hay tareas pendientes. El equipo está libre."
        tarea_completada = self.pila_tareas.pop()
        return f"[POP]: Tarea completada ---> '{tarea_completada}'"

    def ver_proxima_tarea(self):
        """
        Operación PEEK: muestra la tarea actual sin eliminarla
        """
        if self.esta_vacia():
            return "Sin tareas pendientes."
        return f"Tarea pendiente actual (tope): '{self.pila_tareas[-1]}'"

    def esta_vacia(self):
        return len(self.pila_tareas) == 0


# --- Simulación del sistema de gestión de tareas ---
print("--- Sistema de Gestión de Tareas (LIFO) ---\n")

mi_gestor = GestorTareas()

# Asignación de tareas (PUSH)
mi_gestor.agregar_tarea("Diseñar base de datos")
mi_gestor.agregar_tarea("Crear API de usuarios")
mi_gestor.agregar_tarea("Corregir bug crítico en login")

print("\n--- Estado actual ---")
print(mi_gestor.ver_proxima_tarea())

# Flujo de trabajo (POP)
print("\n--- Flujo de trabajo ---")
print(mi_gestor.completar_tarea())
print(mi_gestor.completar_tarea())

print("\n--- Verificación final ---")
print(mi_gestor.ver_proxima_tarea())
