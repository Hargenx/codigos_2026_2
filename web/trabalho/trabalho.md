# AVALIAÇÃO

**Instituição:** Universidade Estácio de Sá  **Professor:** Raphael Mauricio Sanches de Jesus  **Data:** 13/11/2026 **Valor:** 2,0 pontos

**Aluno(a):** _______________________________ **Matrícula:** __________________  **Nota:** ____ / 2,0

## Instruções gerais

- Leia atentamente os enunciados antes de responder.
- A avaliação é individual e sem consulta.
- Utilize caneta azul ou preta.
- Respostas parcialmente corretas poderão receber pontuação proporcional.

---

### QUESTÃO 1 — Identificação de erros em HTML e CSS (0,4 ponto)

Um desenvolvedor criou o código abaixo para apresentar um cartão de perfil em uma página web. Entretanto, cometeu **três erros** que impedem a estrutura de funcionar conforme o esperado.

```html
<style>
    .perfil {
        background-color = lightblue;
        color: black;
        padding: 20px;
    }
</style>

<div class="perfil">
    <h1>Meu Perfil<h1>
    <img href="foto.png" alt="Foto do perfil">
</div>
```

**Solicita-se:**

a) Identifique os três erros presentes no código. (0,15 ponto)

b) Reescreva o código corrigindo os erros identificados. (0,25 ponto)

### QUESTÃO 2 — Correção de código PHP (0,4 ponto)

Uma página PHP precisa apresentar uma mensagem informando o nome de um produto e seu preço.

O programador escreveu o seguinte código:

```php
<?php
    produto = "Teclado";
    $preco = 80;

    echo "Produto: " + $produto;
    echo " - Preço: R$ " . $preco
?>
```

Entretanto, o código contém **três erros**.

**Solicita-se:**

a) Identifique os três erros. (0,15 ponto)

b) Reescreva o código corrigido. (0,25 ponto)

### QUESTÃO 3 — Condicionais e operadores em JavaScript (0,4 ponto)

Uma loja virtual utiliza o código JavaScript abaixo para calcular o preço final de uma compra.

```javascript
let preco = 100;
let desconto = 0;

if (preco >= 100) {
    desconto = 20;
} else {
    desconto = 10;
}

let total = preco - desconto;

if (total < 90) {
    total = total + 5;
}

console.log(total);
```

**Solicita-se:**

a) Qual será o valor final exibido no console? (0,2 ponto)

b) Explique quais condições foram verdadeiras e como elas influenciaram o resultado. (0,2 ponto)

### QUESTÃO 4 — Laços de repetição em PHP (0,4 ponto)

Um programa PHP utiliza um laço `for` para realizar cálculos sucessivos.

Observe:

```php
<?php
    $total = 0;

    for ($i = 1; $i <= 4; $i++) {
        if ($i % 2 == 0) {
            $total = $total + $i;
        }
    }

    echo $total;
?>
```

**Solicita-se:**

a) Preencha a tabela acompanhando a execução do programa. (0,25 ponto)

| Valor de $i | $i é par? | Valor de $total |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |

b) Qual número será apresentado na tela ao final? (0,15 ponto)

**Resposta:** ______________________

### QUESTÃO 5 — Arrays e manipulação de dados em JavaScript (0,4 ponto)

Uma aplicação web mantém uma lista de tecnologias estudadas pelos alunos.

Analise o código:

```javascript
let tecnologias = ["HTML", "CSS", "PHP"];

tecnologias[1] = "JavaScript";
tecnologias.push("SQL");

let mensagem = tecnologias[1] + " e " +
               tecnologias[3];

console.log(mensagem);
```

**Solicita-se:**

a) Qual será o conteúdo final do array `tecnologias`? (0,2 ponto)

b) Qual será a mensagem exata exibida no console? (0,2 ponto)
