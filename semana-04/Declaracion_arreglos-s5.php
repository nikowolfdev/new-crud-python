<?php
// --- Declaración de arreglo (sintaxis) ---

/**
 * Se declara un arreglo que declara a un alumno
 * Utilizaremos claves asociativas ("nombre", "notas") para dar contexto.
 */
$alumno = [
    "nombre" => "juan",
    "apellido" => "Pérez",
    // Dentro anidamos otro arreglo para las calificaciones
    "calificaciones" => [
        "Matemáticas" => 6.5,
        "Lenguaje" => 5.8,
        "Historia" => 6.2,
    ]
 ];

 //Visualización de prueba para verificar estructura 
 echo "Alumno registrado "  .  $alumno["nombre"] . " " . $alumno["apellido"];
 ?>
