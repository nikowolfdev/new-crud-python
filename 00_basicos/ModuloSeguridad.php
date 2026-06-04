<!DOCTYPE html>
<html lang="es">
<body>
    <h3>Control de Acceso StarX</h3>
    <form method="POST">
        Usuario: <input type="text" name="usuario" placeholder="Ej: Nicolas1"><br><br>
        Clave: <input type="text" name="clave" placeholder="Ej: CLAVEA8QXY"><br><br>
        <input type="submit" value="Validar">
    </form>
    <br>

    <?php
    if ($_POST) {
        // Captura de datos del formulario
        $user = $_POST['usuario'];
        $pass = $_POST['clave'];
        
        // Llamada a la función definida por el usuario
        echo validarAcceso($user, $pass);
    }

    /**
     * Función definida por el usuario que integra funciones internas.
     */
    function validarAcceso($usuario, $clave) {
        
        // --- VALIDACIÓN DE USUARIO (Uso de funciones internas) ---
        // strlen: Verifica longitud máxima
        if (strlen($usuario) > 12) return "Error: Usuario excede 12 caracteres.";
        
        // ctype_upper: Verifica mayúscula inicial
        if (!ctype_upper($usuario[0])) return "Error: Usuario debe iniciar con mayúscula.";
        
        // ctype_digit y substr: Verifica dígito final
        if (!ctype_digit(substr($usuario, -1))) return "Error: Usuario debe terminar en número.";
        
        // preg_match: Verifica existencia de números (expresión regular)
        if (preg_match('/\d/', $usuario) === 0) return "Error: Usuario debe contener números.";

        // --- VALIDACIÓN DE CLAVE ---
        // Regla: Longitud exacta 10
        if (strlen($clave) !== 10) return "Error: La clave debe tener 10 caracteres exactos.";
        
        // Regla: Solo mayúsculas (permitiendo números)
        // Comparamos la clave con su versión convertida a mayúsculas
        if ($clave !== strtoupper($clave)) return "Error: La clave debe ser solo letras mayúsculas.";
        
        // Regla: Contener código 'A8Q'
        // strpos: Busca la posición de la subcadena
        if (strpos($clave, 'A8Q') === false) return "Error: Falta el código de seguridad 'A8Q'.";

        return "<strong>Acceso Concedido. Bienvenido al Sistema Estadístico.</strong>";
    }
    ?>
</body>
</html>