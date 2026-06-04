<?php
require_once 'conexion_db.php';

// =================================================================
// 🧠 MODELO
// =================================================================

function registrarProducto($nombre, $cantidad, $ubicacion) {
    $link = conectarSistema();
    
    // Limpieza de seguridad
    $nombre = mysqli_real_escape_string($link, $nombre);
    
    // Inserción con fecha automática (NOW)
    $sql = "INSERT INTO inventario (nombre_producto, cantidad, ubicacion, fecha_llegada) 
            VALUES ('$nombre', $cantidad, '$ubicacion', NOW())";
            
    if (mysqli_query($link, $sql)) {
        $msg = "✅ Producto guardado correctamente.";
    } else {
        $msg = "❌ Error: " . mysqli_error($link);
    }
    mysqli_close($link);
    return $msg;
}

function validarAcceso($user, $pass) {
    $link = conectarSistema();
    
    // Búsqueda exacta de usuario y clave
    $sql = "SELECT id_empleado FROM empleados 
            WHERE usuario = '$user' AND password = '$pass'";
            
    $resultado = mysqli_query($link, $sql);
    
    // Si encuentra 1 o más filas, es verdadero
    if (mysqli_num_rows($resultado) > 0) {
        return true; 
    }
    return false;
}

// =================================================================
// 🎮 CONTROLADOR (Decide qué hacer)
// =================================================================

$mensajeSistema = ""; // Variable vacía para mensajes

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    
    // Opción A: Alguien apretó "Ingresar"
    if (isset($_POST['btn_login'])) {
        $u = $_POST['usuario'];
        $p = $_POST['clave'];
        
        if (validarAcceso($u, $p)) {
            $mensajeSistema = "Bienvenido al Sistema, $u.";
        } else {
            $mensajeSistema = "Acceso Denegado.";
        }
    }
    
    // Opción B: Alguien apretó "Registrar"
    if (isset($_POST['btn_inventario'])) {
        $prod = $_POST['producto'];
        $cant = $_POST['cantidad'];
        $ubic = $_POST['ubicacion'];
        
        // Llamamos al Modelo
        $mensajeSistema = registrarProducto($prod, $cant, $ubic);
    }
}
?>

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Sistema Logístico ABC</title>
</head>
<body>

    <?php if ($mensajeSistema != ""): ?>
        <h3 style="color: blue; border: 1px solid blue; padding: 10px;">
            Respuesta: <?php echo $mensajeSistema; ?>
        </h3>
    <?php endif; ?>

    <hr>

    <h3>🔐 Control de Acceso</h3>
    <form method="POST">
        Usuario: <input type="text" name="usuario"><br><br>
        Clave: <input type="password" name="clave"><br><br>
        <input type="submit" name="btn_login" value="INGRESAR">
    </form>

    <hr>

    <h3>📦 Registro de Inventario</h3>
    <form method="POST">
        Producto: <input type="text" name="producto"><br><br>
        Cantidad: <input type="number" name="cantidad"><br><br>
        Ubicación: <input type="text" name="ubicacion"><br><br>
        <input type="submit" name="btn_inventario" value="REGISTRAR">
    </form>

</body>
</html>