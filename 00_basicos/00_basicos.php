<?php
// --- DEFINICIÓN DE FUNCIONES (Sintaxis) ---

/**
 * Función para calcular el volumen de un cilindro.
 * Sintaxis: Palabra reservada 'function' + nombre + (parámetros).
 * Retorna un valor flotante.
 */
function calcularVolumenCilindro($radio, $altura) {
    // Formula: PI * r^2 * h
    // pi() es una función interna nativa de PHP.
    $volumen = pi() * pow($radio, 2) * $altura;
    return $volumen; // 'return' devuelve el resultado al código principal
}

/**
 * Función para calcular el área de un círculo.
 */
function calcularAreaCirculo($radio) {
    // Formula: PI * r^2
    return pi() * pow($radio, 2);
}

/**
 * Función para calcular el área de un triángulo.
 */
function calcularAreaTriangulo($base, $altura) {
    // Formula: (base * altura) / 2
    return ($base * $altura) / 2;
}

// --- EJECUCIÓN DEL PROGRAMA ---

// Datos de prueba
$radioCilindro = 5;
$alturaCilindro = 10;
$baseTriangulo = 8;
$alturaTriangulo = 4;

echo "<h3>Resultados Calculadora StarX:</h3>";
// Llamada a las funciones pasando argumentos por valor [cite: 1106]
echo "Volumen Cilindro: " . number_format(calcularVolumenCilindro($radioCilindro, $alturaCilindro), 2) . " unidades³<br>";
echo "Área Círculo: " . number_format(calcularAreaCirculo($radioCilindro), 2) . " unidades²<br>";
echo "Área Triángulo: " . number_format(calcularAreaTriangulo($baseTriangulo, $alturaTriangulo), 2) . " unidades²<br>";
?>