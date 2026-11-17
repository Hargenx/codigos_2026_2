# Trabalho individual de RAD — SupriDesk (2,0 pontos)

**Disciplina:** Desenvolvimento Rápido de Aplicações em Python (2026.2)  
**Modalidade:** Individual — desenvolvimento em casa  
**Prazo:** 24 horas a partir da publicação da atividade no SAVA(16/11/2026), observando a data e a hora de encerramento registradas na plataforma(17/11/2026).  
**Entrega:** link do repositório GitHub do projeto, enviado **exclusivamente no SAVA**.  
**Valor:** 2,0 pontos.

## Contexto profissional

Uma empresa recebe pedidos internos de materiais (cabos, periféricos, papel e itens de escritório) por mensagens, o que dificulta organizar solicitações, identificar responsáveis pelo atendimento e consultar pedidos concluídos. Você foi contratado para criar o **SupriDesk**, um pequeno sistema desktop de gestão de solicitações, com histórico persistente e regras de atendimento.

## Requisitos obrigatórios

1. **Interface desktop:** criar uma janela com Tkinter/ttk, formulário de cadastro, botões de ação e uma tabela `ttk.Treeview`.
2. **Cadastro e validação:** registrar Setor, Material, Quantidade e Prioridade (Normal/Alta). Gerar ID e data/hora automaticamente; iniciar com status `Pendente`. Bloquear campos vazios e quantidade que não seja inteiro positivo.
3. **Banco de dados:** criar automaticamente `solicitacoes.db` com SQLite; usar SQL parametrizado (`?`) e preservar os dados após reiniciar.
4. **Fluxo de atendimento:** implementar `Pendente → Em atendimento → Atendida` com ações próprias e bloquear transições inválidas ou repetidas.
5. **Pesquisa:** buscar por Setor ou Material; filtrar por Status; limpar filtros; atualizar a tabela após operações.
6. **CSV:** exportar o histórico com cabeçalho e no mínimo ID, setor, material, quantidade, prioridade, status e data/hora.
7. **Organização e documentação:** separar responsabilidades entre interface, banco e regras de negócio (classes ou módulos). Criar `README.md` com instruções de execução, funcionalidades, estrutura e testes.

## Testes mínimos que devem ser descritos no README

- Cadastre `TI / Mouse USB / 5 / Alta` e confira que o status é `Pendente`.
- Tente cadastrar `Administrativo / Papel A4 / 0 / Normal`: a operação deve ser recusada.
- Faça `Pendente → Em atendimento → Atendida` e tente repetir a conclusão: deve ser bloqueada.
- Feche e reabra o sistema: o registro deve permanecer no banco.
- Pesquise `Mouse` ou `TI`, filtre por `Atendida` e exporte o histórico CSV.

## Entrega no SAVA

**Envie somente o link do repositório GitHub**, não capturas de tela isoladas nem um arquivo ZIP como única entrega. O repositório deve estar acessível ao professor, conter os arquivos do projeto e permitir executar a aplicação a partir de uma cópia limpa. O README deve informar o comando de execução (por exemplo, `python main.py`), a versão do Python e eventuais dependências. Não inclua `.venv`, `__pycache__` ou dados pessoais reais. O arquivo `.db` não precisa ser enviado se o programa o cria automaticamente.

**Tecnologias:** Python 3, Tkinter/ttk, `sqlite3` e `csv`. Outras bibliotecas são opcionais, mas devem ser justificadas e descritas em `requirements.txt`. Não são exigidos login, APIs, sistema web ou integração com pagamentos.

## Critérios de avaliação (2,0 pontos)

| Critério | Pontos |
| --- | ---: |
| Interface Tkinter/ttk e tabela utilizável | 0,30 |
| SQLite, consultas parametrizadas e persistência | 0,35 |
| Cadastro correto e validações | 0,35 |
| Fluxo de atendimento e bloqueio de transições inválidas | 0,40 |
| Busca por texto e filtro por status | 0,20 |
| Exportação CSV correta | 0,15 |
| Organização, README e testes documentados | 0,25 |
| **Total** | **2,00** |

## Autoria

O trabalho deve ser individual e demonstrável. Você deverá ser capaz de explicar o funcionamento do código e as principais decisões adotadas. Se utilizar ferramentas de IA, informe no README como elas foram empregadas. O uso de uma ferramenta, por si só, não determina a nota; a correção considera a implementação e a capacidade de demonstrar sua autoria.
