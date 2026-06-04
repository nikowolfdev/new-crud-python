<?php
// --- DATOS DE PRUEBA (Simulación de una clase) ---
$curso = [
    [
        "nombre" => "Ana Silva",
        "notas" => ["Matemáticas" => 7.0, "Lenguaje" => 6.5, "Historia" => 6.8]
    ],
    [
        "nombre" => "Carlos Ruiz",
        "notas" => ["Matemáticas" => 5.5, "Lenguaje" => 6.0, "Historia" => 5.9]
    ],
    [
        "nombre" => "Beatriz Loaiza",
        "notas" => ["Matemáticas" => 6.8, "Lenguaje" => 7.0, "Historia" => 6.5]
    ]
];

echo "<h3>Reporte de Calificaciones</h3>";

// --- OPERACIÓN 1: CÁLCULO DE PROMEDIO POR ALUMNO ---
$sumaPromediosCurso = 0;

foreach ($curso as $alumno) {
    // Según IACC (2023), count() permite contar los elementos para realizar cálculos.
    // array_sum: Suma los valores del arreglo de notas
    $promedioAlumno = array_sum($alumno["notas"]) / count($alumno["notas"]);
    
    // Acumulamos para el promedio general
    $sumaPromediosCurso += $promedioAlumno;
    
    echo "Alumno: " . $alumno["nombre"] . " | Promedio: " . number_format($promedioAlumno, 1) . "<br>";
}

echo "<hr>";

// --- OPERACIÓN 2: CÁLCULO DE PROMEDIO GENERAL DE LA CLASE ---
// Dividimos la suma total de promedios por la cantidad de alumnos en el curso
$promedioGeneral = $sumaPromediosCurso / count($curso);

echo "<strong>Promedio General del Curso: " . number_format($promedioGeneral, 1) . "</strong><br>";

echo "<hr>";

// --- OPERACIÓN 3: SELECCIÓN DE ALUMNO CON CALIFICACIÓN MÁS ALTA ---
// Buscaremos la nota más alta específicamente en "Matemáticas"

$asignaturaBusqueda = "Matemáticas";
$mejorNota = 0; // Inicializamos en 0
$mejorAlumno = "";

foreach ($curso as $alumno) {
    // Condicional: Si la nota actual es mayor a la mejor registrada, la reemplazamos
    if ($alumno["notas"][$asignaturaBusqueda] > $mejorNota) {
        $mejorNota = $alumno["notas"][$asignaturaBusqueda];
        $mejorAlumno = $alumno["nombre"];
    }
}

echo "Alumno destacado en $asignaturaBusqueda: <strong>$mejorAlumno</strong> (Nota: " . number_format($mejorNota, 1) . ")";
?>