import pandas as pd

# Creamos datos ficticios (como si fuera un Excel)
datos = {
    'Producto': ['Manzana', 'Pera', 'Manzana', 'Uva', 'Pera'],
    'Kilos_Vendidos': [10, 5, 8, 20, 7],
    'Precio_Por_Kilo': [1000, 1200, 1000, 2500, 1200]
}

# Lo convertimos en una tabla de Pandas (DataFrame)
df = pd.DataFrame(datos)

# Mostramos la tabla
print("--- Mi Primera Tabla ---")
print(df)

# Una operación real: Calcular venta total por fila
df['Total_Venta'] = df['Kilos_Vendidos'] * df['Precio_Por_Kilo']

print("\n--- Tabla con Cálculos ---")
print(df)