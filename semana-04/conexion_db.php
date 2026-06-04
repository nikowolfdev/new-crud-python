<?php
/**
 * MÓDULO DE CONEXIÓN
 * Autor: Nicolás Alcaíno
 */
function conectarSistema() {
    $servidor = "localhost";
    $usuario = "root";
    $clave = ""; 
    $baseDatos = "logistica_abc";

    // Conexión nativa con MySQLi
    $enlace = mysqli_connect($servidor, $usuario, $clave, $baseDatos);

    if (!$enlace) {
        die("Error de Conexión: " . mysqli_connect_error());
    }
    return $enlace;
}
?>