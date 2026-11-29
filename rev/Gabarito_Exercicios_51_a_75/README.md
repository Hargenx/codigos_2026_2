# Gabarito comentado - Exercícios 51 a 75

Este pacote reúne soluções independentes em Python 3.11+, alinhadas aos 25 enunciados da lista complementar. **Cada questão está resolvida em uma ou mais funções ou métodos**. Utilizamos classes somente para os exercícios 58 e 67, que precisam preservar o estado durante o uso.

## Como usar

- `codigos/q51.py` até `codigos/q75.py`: scripts independentes. Execute com `python codigos/q51.py` (troque 51 pelo número da questão).
- `Gabarito_51_a_75.pdf`: leitura e impressão.
- `Gabarito_51_a_75.md`: versão editável, com código e comentários.
- `testes_gabarito.py`: testes automatizados. Execute `python testes_gabarito.py` dentro desta pasta.

Os scripts com `input()` precisam de entrada interativa, mas seus cálculos principais estão em funções separadas para permitir testes. Os exercícios 59 e 71 contêm, respectivamente, previsão de saída e demonstração de compartilhamento de sublistas.

O exercício 75 utiliza `notas.txt` na pasta de execução. O arquivo `exemplo_notas.txt` pode ser copiado para `notas.txt` para testar; sua execução produzirá `resultado.txt`.

**Critério de linguagem:** funções com nomes descritivos, anotações de tipos, compreensões de lista quando claras, retorno explícito e validação de entradas; mantidas as restrições de cada enunciado (por exemplo, sem `set` nas questões 60/69 e sem `replace` na 73). Classes são introduzidas somente onde agregam clareza.

Para valores monetários de sistemas reais, prefira `decimal.Decimal`; os exemplos preservam números simples e `float` adequados à abordagem introdutória da lista.
