import networkx as nx

class SistemaLogisticoRutas:
    """
    Clase que gestiona la red de distribución mediante Grafos y Árboles
    para la optimización de entregas.
    """
    def __init__(self):
        # Se inicializa un grafo no dirigido con NetworkX
        self.grafo_rutas = nx.Graph()

    def agregar_ruta(self, ciudad_origen, ciudad_destino, distancia_km):
        """
        Añade una conexión (arista) entre dos ciudades (nodos) con un peso (distancia).
        """
        self.grafo_rutas.add_edge(ciudad_origen, ciudad_destino, weight=distancia_km)

    def calcular_ruta_optima(self, origen, destino):
        """
        Aplica un algoritmo de búsqueda en grafos para encontrar el camino más corto.
        """
        try:
            # Se utiliza el algoritmo de Dijkstra provisto por NetworkX
            ruta = nx.shortest_path(self.grafo_rutas, source=origen, target=destino, weight='weight')
            distancia_total = nx.shortest_path_length(self.grafo_rutas, source=origen, target=destino, weight='weight')
            
            print(f"\n[RUTA ÓPTIMA] Para entregar el paquete de {origen} a {destino}:")
            print(f" -> Secuencia de ciudades: {' -> '.join(ruta)}")
            print(f" -> Distancia total estimada: {distancia_total} km")
        except nx.NetworkXNoPath:
            print(f"[ERROR] No existe una ruta posible entre {origen} y {destino}.")

    def generar_arbol_expansion_minima(self):
        """
        Extrae un árbol de expansión mínima (MST) del grafo principal.
        Este árbol conecta todas las ciudades con el menor costo total posible,
        ideal para diseñar rutas troncales de distribución sin redundancias.
        """
        # Se genera el árbol utilizando el algoritmo de Kruskal
        arbol_mst = nx.minimum_spanning_tree(self.grafo_rutas)
        
        print("\n[ÁRBOL DE EXPANSIÓN MÍNIMA] Conexiones troncales optimizadas de la red:")
        costo_total_red = 0
        for origen, destino, datos in arbol_mst.edges(data=True):
            peso = datos['weight']
            costo_total_red += peso
            print(f" - Enlace principal: {origen} <--> {destino} ({peso} km)")
        print(f" -> Longitud total de la red troncal: {costo_total_red} km\n")

# --- EJECUCIÓN DEL SISTEMA ---
if __name__ == "__main__":
    sistema = SistemaLogisticoRutas()

    # 1. Modelado del Grafo Logístico (Nodos y Aristas Ponderadas)
    sistema.agregar_ruta("Santiago", "Valparaíso", 115)
    sistema.agregar_ruta("Santiago", "Rancagua", 87)
    sistema.agregar_ruta("Valparaíso", "San Antonio", 105)
    sistema.agregar_ruta("Rancagua", "San Fernando", 55)
    sistema.agregar_ruta("San Antonio", "Rancagua", 110)
    sistema.agregar_ruta("San Fernando", "Curicó", 53)
    
    # 2. Búsqueda de ruta óptima en el Grafo (Punto a Punto)
    sistema.calcular_ruta_optima("Valparaíso", "Curicó")

    # 3. Generación del Árbol de la red (Optimización global)
    sistema.generar_arbol_expansion_minima()