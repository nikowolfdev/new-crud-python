<?php
// --- DECLARACIÓN DE FUNCIONES (Sintaxis Modular) ---

/**
 * Calcula el volumen de un cilindro.
 * Sintaxis: function nombre($parametro1, $parametro2) { instrucciones; return valor; }
 */
function calcularVolumenCilindro($radio, $altura) {
    // Uso de función matemática nativa pi() y pow() para elevar al cuadrado
    $volumen = pi() * pow($radio, 2) * $altura;
    return $volumen; 
}

/**
 * Calcula el área de un círculo.
 */
function calcularAreaCirculo($radio) {
    return pi() * pow($radio, 2);
}

/**
 * Calcula el área de un triángulo.
 */
function calcularAreaTriangulo($base, $altura) {
    return ($base * $altura) / 2;
}

// --- EJECUCIÓN DEL PROGRAMA ---
$radioCilindro = 5;
$alturaCilindro = 10;
$baseTri = 8;
$alturaTri = 4;

echo "<h3>Resultados Calculadora Geométrica StarX:</h3>";
echo "Volumen Cilindro: " . number_format(calcularVolumenCilindro($radioCilindro, $alturaCilindro), 2) . " u³<br>";
echo "Área Círculo: " . number_format(calcularAreaCirculo($radioCilindro), 2) . " u²<br>";
echo "Área Triángulo: " . number_format(calcularAreaTriangulo($baseTri, $alturaTri), 2) . " u²<br>";
?>