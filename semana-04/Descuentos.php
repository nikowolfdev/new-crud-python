<?php
// Lógica de descuentos por umbral de compra 
$totalCarrito = 150000; //valor de ejemplo
$categoriaCliente = "VIP"; 

//sintaxis: if (condición) {bloque de código}
if ($totalCarrito >= 200000) {
    // si supera los 200k, aplica 20%
    $descuento = 0.20;
} elseif ($totalCarrito >= 100000 && $categoriaCliente == "VIP" ) {
    // uso de operadores lógicos para operaciones complejas: 15%
    $descuento = 0.15;
} elseif ($totalCarrito >= 100000){
    // si es usuario normal sobre 100k: 10%
    $descuento = 0.10;
} else {
    // caso por defecto (else) : sin descuento 
    $descuento = 0.0;
}

echo "Descuento aplicado: " . ($descuento * 100) . "%";
?>
