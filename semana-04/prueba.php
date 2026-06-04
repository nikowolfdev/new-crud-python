<?php

// --- ACTIVIDAD 1: PROGRAMA DE REGISTRO Y FACTURACIÓN ---



/**

 * Función para validar Usuario y Clave según requerimientos de Reyna Cars.

 * Regla 1: Usuario 6 caracteres en minúscula.

 * Regla 2: Clave mayúscula, mínimo 6 caracteres.

 */

function validarAcceso($usuario, $clave) {

    // Validamos longitud exacta de 6 y que sea minúscula (ctype_lower)

    if (strlen($usuario) !== 6 || !ctype_lower($usuario)) {

        return "Error: El usuario debe tener 6 caracteres y ser minúscula.";

    }

    // Validamos longitud mínima 6 y mayúscula (ctype_upper)

    if (strlen($clave) < 6 || !ctype_upper($clave)) {

        return "Error: La clave debe ser mayúscula y tener mínimo 6 caracteres.";

    }

    return "OK";

}



// --- PROCESAMIENTO DEL FORMULARIO ---

if ($_SERVER["REQUEST_METHOD"] == "POST") {

    

    // 1. Captura de Datos de Usuario

    $user = $_POST['usuario'];

    $pass = $_POST['clave'];

    

    // Validamos antes de procesar

    $validacion = validarAcceso($user, $pass);

    

    if ($validacion === "OK") {

        echo "<h3>Factura Generada - Reyna Cars</h3>";

        echo "<strong>Atendido por:</strong> $user <br><hr>";

        

        // 2. Mostrar Datos del Cliente

        echo "<h4>Datos del Cliente</h4>";

        echo "Nombre: " . $_POST['nombre_cliente'] . " " . $_POST['apellido_cliente'] . "<br>";

        echo "RUT: " . $_POST['rut_cliente'] . "<br>";

        echo "Dirección: " . $_POST['direccion_cliente'] . "<br>";

        echo "Sexo: " . $_POST['sexo_cliente'] . "<br><hr>";

        

        // 3. Procesamiento de Repuestos (Máximo 3 artículos)

        echo "<h4>Detalle de Compra (Máx 3 ítems)</h4>";

        $total = 0;

        

        // Recorremos los productos enviados desde el formulario

        // Usamos un bucle 'for' limitado a 3 iteraciones por regla de negocio

        for ($i = 0; $i < 3; $i++) {

            if (!empty($_POST['producto'][$i]) && !empty($_POST['precio'][$i])) {

                $nombreProd = $_POST['producto'][$i];

                $precioProd = $_POST['precio'][$i];

                

                echo "Ítem " . ($i+1) . ": $nombreProd - $" . number_format($precioProd, 0) . "<br>";

                $total += $precioProd;

            }

        }

        echo "<br><strong>TOTAL A PAGAR: $" . number_format($total, 0) . "</strong>";

        

    } else {

        // Si falla la validación del usuario, no mostramos factura

        echo "<h3 style='color:red'>$validacion</h3>";

    }

}

?>



<form method="POST" action="">

    <h3>1. Registro de Usuario (Vendedor)</h3>

    Usuario (6 letras minúsculas): <input type="text" name="usuario" required><br>

    Clave (Mayúsculas, min 6): <input type="password" name="clave" required><br>

    

    <h3>2. Registro de Cliente</h3>

    Nombre: <input type="text" name="nombre_cliente" required>

    Apellido: <input type="text" name="apellido_cliente" required><br>

    RUT: <input type="text" name="rut_cliente">

    Sexo: 

    <select name="sexo_cliente">

        <option value="F">Femenino</option>

        <option value="M">Masculino</option>

    </select><br>

    Dirección: <input type="text" name="direccion_cliente"><br>

    

    <h3>3. Registro de Repuestos (Factura)</h3>

    <div style="border:1px solid #ccc; padding:10px;">

        Repuesto 1: <input type="text" name="producto[]" placeholder="Marca/Modelo"> 

        Precio: <input type="number" name="precio[]"><br>

        

        Repuesto 2: <input type="text" name="producto[]" placeholder="Marca/Modelo"> 

        Precio: <input type="number" name="precio[]"><br>

        

        Repuesto 3: <input type="text" name="producto[]" placeholder="Marca/Modelo"> 

        Precio: <input type="number" name="precio[]"><br>

    </div>

    

    <br><input type="submit" value="GENERAR FACTURA">

</form>