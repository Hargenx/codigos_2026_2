<?php
    $produto = "Teclado";
    $preco = 80;

    $total = 0;

    for ($i = 1; $i <= 4; $i++) {
        if ($i % 2 == 0) {
            $total = $total + $i;
        }
    }

    echo "Produto: " . $produto;
    echo " - Preço: R$ " . $preco;

    echo "\n" . $total;
?>