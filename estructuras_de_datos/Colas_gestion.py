from collections import deque

class SistemaGestionColas:
    def __init__(self):
        """
        Inicializa un diccionario que contiene una cola (deque)
        para cada departamento de la empresa.
        """
        self.colas = {
            "Servicios Generales": deque(),
            "Administración": deque(),
            "Facturación": deque(),
            "Tecnología": deque(),
            "Mercadeo": deque()
        }

    def insertar_cliente(self, nombre, area):
        """
        Operación ENQUEUE:
        Inserta un cliente al final de la cola correspondiente.
        """
        if area in self.colas:
            self.colas[area].append(nombre)
            print(f"[INGRESO] {nombre} registrado en {area}.")
        else:
            print("[ERROR] Área no válida.")

    def eliminar_cliente(self, area):
        """
        Operación DEQUEUE:
        Atiende al cliente ubicado al frente de la cola.
        """
        if area in self.colas:
            if self.colas[area]:
                cliente = self.colas[area].popleft()
                print(f"[ATENCIÓN] {cliente} pasa a {area}.")
                return cliente
            else:
                print(f"[SISTEMA] No hay clientes en {area}.")
        else:
            print("[ERROR] Área no válida.")

    def mostrar_estado(self, area):
        """
        Muestra el estado actual de la cola en un departamento.
        """
        if area in self.colas:
            print(f"\nCola actual en {area}:")
            for i, cliente in enumerate(self.colas[area], start=1):
                print(f"{i}. {cliente}")
        else:
            print("[ERROR] Área no válida.")


if __name__ == "__main__":
    sistema = SistemaGestionColas()

    sistema.insertar_cliente("Nicolás Alcaíno", "Tecnología")
    sistema.insertar_cliente("Ana Pérez", "Facturación")
    sistema.insertar_cliente("Luis Gómez", "Facturación")

    sistema.mostrar_estado("Facturación")

    sistema.eliminar_cliente("Facturación")
    sistema.mostrar_estado("Facturación")
