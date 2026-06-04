<?php
// Ejemplo con Bucle FOR para sumar totales
// Estructura: Inicialización ($i=0); Condición ($i < conteo); Incremento ($i++)
$productos = [
    ["nombre" => "Teclado", "precio" => 25000],
    ["nombre" => "Mouse", "precio" => 15000]
];
$totalCompra = 0;

for ($i = 0; $i < count($productos); $i++) {
    // Acceso al array mediante índice numérico $i
    $totalCompra += $productos[$i]["precio"];
}
echo "Total calculado con FOR: $" . $totalCompra;
?>
