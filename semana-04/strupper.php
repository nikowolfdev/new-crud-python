<?php
echo "<h3>1. Resultados de Estandarización</h3>";

$codigoProducto = "prod-x20-beta";
$emailUsuario = "Usuario@Ejemplo.Com";

// Transformación
$skuNormalizado = strtoupper($codigoProducto); 
$emailNormalizado = strtolower($emailUsuario);

// Salida de datos (Output)
echo "SKU Original: $codigoProducto | SKU Normalizado: <strong>$skuNormalizado</strong><br>";
echo "Email Original: $emailUsuario | Email Normalizado: <strong>$emailNormalizado</strong><br>";
?>