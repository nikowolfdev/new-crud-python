<?php
echo "<hr><h3>3. Reporte de Limpieza de Datos (Sanitización)</h3>";

$inputSucio = "   usuario_tec   "; // Cadena con 3 espacios a cada lado
$longitudOriginal = strlen($inputSucio);

// Cálculos matemáticos usando las funciones de limpieza
// Para saber cuántos había a la izquierda: Largo Total - Largo sin izquierda
$espaciosIzquierda = $longitudOriginal - strlen(ltrim($inputSucio));

// Para saber cuántos había a la derecha: Largo total - Largo sin derecha
$espaciosDerecha = $longitudOriginal - strlen(rtrim($inputSucio));

//Limpieza Total
$usuarioLimpio = trim($inputSucio);

echo "Cadena Original: '<strong>$inputSucio</strong>' (Largo: $longitudOriginal bytes)<br>";
echo "Espacios eliminados a la IZQUIERDA: <strong>$espaciosIzquierda</strong><br>";
echo "Espacios eliminados a la DERECHA: <strong>$espaciosDerecha</strong><br>";
echo "Cadena Final Limpia: '<strong>$usuarioLimpio</strong>'<br>";
echo "<br><hr>"
?>