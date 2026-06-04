<?php
// lista de productos en el carrito
$carrito = [
    ["producto" => "monitor", "precio" => "100000"],
    ["producto" => "silla", "precio" => "80000"]
];

$acumuladoDescuento = 0;

//sintaxis foreach ($array as $valor)
// recorremos el arreglo directamente, abstrayendo la lógica del índice
foreach ($carrito as $item){
    //aplicamos 5% de descuento a cada ítem individualmente 
    $montoDescuento = $item["precio"] * 0.05;
    $acumuladoDescuento =+ $montoDescuento;

    echo "Descuento en " . $item["producto"] . ": $" . $montoDescuento . "<br>";
}

echo "<strong>Ahorro total para el cliente: " . $acumuladoDescuento . "</strong>";

?>