# Clínica Veterinária

Projeto da disciplina de Estrutura de Dados (FATEC). O sistema simula um atendimento completo numa clínica veterinária: chegada do animal, fila de espera, diagnóstico, medicamentos e procedimentos, alta, fechamento do prontuário e pagamento.

## Link da apresentação:
https://youtu.be/vC3BB8aCHmU

## Como executar

Precisa só do Python 3

```
python3 main.py
python3 testes.py
```

O `main.py` roda a simulação e o `testes.py` confere cada parte com `assert`.

## Organização

A pasta `estruturas/` tem as estruturas genéricas, que não sabem nada da clínica:

- `lista.py`: lista simplesmente encadeada (`Lista`), com `adicionar`, `buscar` e `remover`
- `fila.py`: fila encadeada (`Fila`), com `enfileirar`, `desenfileirar`, `primeiro` e `vazia`
- `arvore.py`: nó de árvore com qualquer quantidade de filhos (`NoArvore`), com `adicionar_filho`, `exibir` e `buscar`

A pasta `clinica/` tem as regras da clínica e usa essas estruturas:

- `tutores.py`: cadastro de tutores e animais
- `atendimento.py`: fila de espera e consultórios
- `diagnostico.py`: árvore de sistemas do animal
- `estoque.py`: produtos, lotes, perdas e alerta de estoque mínimo
- `prontuario.py`: prontuários abertos, medicamentos e procedimentos
- `pagamento.py`: fechamento, pagamento e registro do que cada animal consumiu

A busca e a remoção na `Lista` recebem uma função que diz qual item é o procurado, por exemplo `lambda tutor: tutor.cpf == cpf`. Com isso a mesma lista serve para tutores, animais, produtos e prontuários.

## Combinações de estruturas

### Atendimento com prioridade: Fila + Fila

Classe `Atendimento`, métodos `chegar`, `chamar` e `liberar_consultorio`.

São duas filas, `emergencia` e `normal`. O `chegar` coloca o animal numa delas. O `chamar` tira da fila de emergência e, se ela estiver vazia, tira da fila normal. O `liberar_consultorio` libera uma sala e já chama o próximo.

Com duas filas, a emergência passa na frente e a ordem de chegada continua valendo dentro de cada grupo. Entrar e sair da fila custa O(1). Numa fila só, cada emergência teria que ser inserida no meio, depois da última emergência, o que custa O(n).

### Estoque: Lista de produtos, cada um com uma Fila de lotes

Classes `Estoque` e `Produto`, métodos `comprar`, `baixar`, `descartar_vencidos`, `ajustar` e `verificar_minimo`.

O `baixar` percorre a lista até achar o produto, O(p) para p produtos. Depois consome os lotes pelo início da fila, que é sempre o lote comprado primeiro. O `descartar_vencidos` tira os lotes da fila um por um, manda os vencidos para a lista `perdas` e coloca os outros numa fila nova, O(k) para k lotes.

Os lotes entram na fila na ordem em que as compras são cadastradas, então as compras precisam ser lançadas em ordem de data.

Se todos os lotes de todos os produtos ficassem numa lista só, cada baixa teria que passar por lotes de outros produtos e ainda procurar o mais antigo. Separando por produto, o mais antigo é sempre o primeiro da fila.

### Tutores e animais: Lista de tutores, cada um com uma Lista de animais

Classes `CadastroTutores` e `Tutor`, métodos `cadastrar_tutor`, `buscar_tutor`, `remover_tutor`, `cadastrar_animal`, `buscar_animal` e `remover_animal`.

O `buscar_animal` procura o tutor pelo CPF e depois o animal pelo nome dentro da lista desse tutor, O(t + a). Cada tutor pode ter quantos animais quiser, porque a lista cresce sem limite.

Numa lista só de animais, cada animal precisaria repetir nome, CPF e telefone do tutor, e para mudar o telefone seria preciso mexer em todos os animais dele.

### Árvore de sistemas: árvore com filhos em Lista

Classe `NoArvore`, métodos `adicionar_filho`, `exibir` e `buscar`. As funções `criar_arvore` e `marcar_alterado` ficam em `diagnostico.py`.

Cada nó guarda os filhos numa `Lista`, então um nó pode ter de zero a N filhos. O `exibir` faz o percurso em pré-ordem: mostra o nó e depois chama `exibir` em cada filho com um nível a mais de recuo. Cada prontuário cria a sua própria árvore, para o diagnóstico de um animal não misturar com o de outro.

### Prontuário e pagamento

O `Prontuarios` guarda os prontuários abertos numa `Lista`, e cada `Prontuario` tem uma lista de medicamentos e outra de procedimentos, que podem ser adicionados e removidos até o fechamento.

O `fechar` da classe `Caixa` só aceita prontuário com alta. Antes de baixar qualquer medicamento, ele confere se tem estoque para todos, assim uma baixa nunca fica pela metade. A baixa usa o lote mais antigo e cada lote usado vira um `Consumo` com tutor, animal, produto, lote, quantidade e valor. Por último ele cria o `Pagamento` e tira o prontuário da lista de abertos.
