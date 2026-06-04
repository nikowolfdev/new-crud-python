<?php
function validarCredenciales($usuario, $password) {
    // A. VALIDACIÓN DE USUARIO
    // 1. Validar longitud exacta (8 caracteres)
    // CORRECCIÓN: Usamos strlen, no starlen
    if (strlen($usuario) !== 8) {
        return "Error Usuario: Debe tener exactamente 8 caracteres.";
    }
    
    // 2. Validar sufijo 'TEC' (últimos 3 caracteres)
    $sufijo = substr($usuario, -3);
    if (strtoupper($sufijo) !== "TEC") {
        return "Error Usuario: Debe terminar en 'TEC'.";
    }

    // B. VALIDACIÓN DE CONTRASEÑA
    // 1. Validar longitud mínima
    // CORRECCIÓN: Usamos strlen aquí también
    if (strlen($password) < 6) {
        return "Error Clave: Longitud mínima de 6 caracteres.";
    }
    
    // 2. Validar primera letra mayúscula (Posición 0)
    if ($password[0] !== strtoupper($password[0])) {
        return "Error Clave: Debe comenzar con una letra mayúscula.";
    }
    
    // 3. Validar cuarto carácter '*' (Posición 3)
    $cuartoCaracter = substr($password, 3, 1);
    if ($cuartoCaracter !== "*") {
        return "Error Clave: El cuarto carácter debe ser un asterisco (*).";
    }

    return "✅ Validación Exitosa: Credenciales correctas.";
}

// Pruebas de ejecución
echo validarCredenciales("JuanTEC", "Pass*123") . "<br>";    // Error longitud usuario
echo validarCredenciales("JuanPTEC", "pass*123") . "<br>";   // Error mayúscula inicial
echo validarCredenciales("JuanPTEC", "Pass-123") . "<br>";   // Error falta asterisco
echo validarCredenciales("JuanPTEC", "Pass*123") . "<br>";   // Éxito
?>