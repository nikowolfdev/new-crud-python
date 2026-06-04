class NodoPaquete:
    """
    Representa un paquete individual dentro de la lista doblemente enlazada.
    Incluye punteros hacia el paquete anterior y el siguiente.
    """
    def __init__(self, codigo_tracking, direccion):
        self.codigo = codigo_tracking
        self.direccion = direccion
        self.estado = "En Centro de Distribución"
        self.siguiente = None  # Referencia al nodo posterior
        self.anterior = None   # Referencia al nodo previo

class RutaLogistica:
    """
    Estructura de Lista Doblemente Enlazada para gestionar la ruta de entregas.
    """
    def __init__(self):
        self.cabeza = None  # Inicio de la ruta

    def insertar_paquete(self, codigo, direccion):
        """Operación de INSERCIÓN al final de la ruta logística."""
        nuevo_paquete = NodoPaquete(codigo, direccion)
        
        if self.cabeza is None:
            self.cabeza = nuevo_paquete
            print(f"[+] Paquete {codigo} asignado como inicio de ruta.")
            return

        nodo_actual = self.cabeza
        while nodo_actual.siguiente is not None:
            nodo_actual = nodo_actual.siguiente
            
        # Enlaces bidireccionales
        nodo_actual.siguiente = nuevo_paquete
        nuevo_paquete.anterior = nodo_actual
        print(f"[+] Paquete {codigo} agregado a la ruta hacia {direccion}.")

    def buscar_y_actualizar(self, codigo, nuevo_estado):
        """Operación de BÚSQUEDA para actualizar el estado del envío."""
        nodo_actual = self.cabeza
        while nodo_actual is not None:
            if nodo_actual.codigo == codigo:
                nodo_actual.estado = nuevo_estado
                print(f"[UPDATE] Estado del paquete {codigo} actualizado a: '{nuevo_estado}'.")
                return True
            nodo_actual = nodo_actual.siguiente
            
        print(f"[!] Paquete {codigo} no encontrado en la ruta activa.")
        return False

    def eliminar_entregado(self, codigo):
        """Operación de ELIMINACIÓN aislando el nodo y actualizando enlaces."""
        nodo_actual = self.cabeza

        while nodo_actual is not None:
            if nodo_actual.codigo == codigo:
                # Caso A: Eliminar el primer nodo (cabeza)
                if nodo_actual.anterior is None:
                    self.cabeza = nodo_actual.siguiente
                    if self.cabeza is not None:
                        self.cabeza.anterior = None
                # Caso B: Eliminar nodo intermedio o final
                else:
                    nodo_actual.anterior.siguiente = nodo_actual.siguiente
                    if nodo_actual.siguiente is not None:
                        nodo_actual.siguiente.anterior = nodo_actual.anterior
                
                print(f"[-] Paquete {codigo} eliminado de la ruta (Completado).")
                return True
                
            nodo_actual = nodo_actual.siguiente
            
        print(f"[!] Error al eliminar: Paquete {codigo} no existe.")
        return False

    def mostrar_ruta_ascendente(self):
        """Operación de RECORRIDO en dirección ascendente (adelante)."""
        print("\n--- MANIFIESTO DE RUTA (Ascendente) ---")
        nodo_actual = self.cabeza
        if nodo_actual is None:
            print("  La ruta está vacía.")
            return

        while nodo_actual is not None:
            print(f" -> [{nodo_actual.codigo}] {nodo_actual.direccion} | Estado: {nodo_actual.estado}")
            nodo_actual = nodo_actual.siguiente
        print("---------------------------------------\n")


# --- EJECUCIÓN DEL SISTEMA ---
if __name__ == "__main__":
    sistema_rutas = RutaLogistica()

    # 1. Inserción de paquetes (Ruteo optimizado)
    sistema_rutas.insertar_paquete("TRK-101", "Sector Norte - Zona A")
    sistema_rutas.insertar_paquete("TRK-102", "Sector Industrial - Zona B")
    sistema_rutas.insertar_paquete("TRK-103", "Sector Sur - Zona C")

    sistema_rutas.mostrar_ruta_ascendente()

    # 2. Búsqueda y actualización de estado
    sistema_rutas.buscar_y_actualizar("TRK-102", "En tránsito")
    
    # 3. Eliminación de un paquete tras entrega exitosa
    sistema_rutas.buscar_y_actualizar("TRK-101", "Entregado exitosamente")
    sistema_rutas.eliminar_entregado("TRK-101")

    # Mostrar estado final de la ruta
    sistema_rutas.mostrar_ruta_ascendente()