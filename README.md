# Oficina Mecânica

Projeto 2 de Estrutura de Dados da FATEC Rio Claro. O programa acompanha um carro desde que ele chega na oficina até o cliente pagar a ordem de serviço (OS): espera pelo box, diagnóstico, troca de peças, remontagem e pagamento.

## Link video
https://youtu.be/U9mbYwRiTeA

## Rodando

Só precisa do Python 3.

```
python3 main.py
python3 testes.py
```

O `main.py` faz um atendimento de exemplo do começo ao fim e mostra cada passo na tela. O `testes.py` testa as classes com `assert` e imprime `ok` se tudo passar.

## Pastas

Em `estruturas/` ficam as estruturas que escrevi para usar no lugar de list, dict e deque. Elas não conhecem nada de oficina:

- `lista.py`: lista simplesmente encadeada (`Lista`) com `adicionar`, `buscar` e `remover`
- `fila.py`: fila encadeada (`Fila`) com `enfileirar`, `desenfileirar`, `primeiro` e `vazia`
- `arvore.py`: nó de árvore (`NoArvore`) com `adicionar_filho`, `exibir` e `buscar`, aceitando quantos filhos precisar

Em `oficina/` ficam as regras do negócio:

- `clientes.py`: clientes e seus veículos
- `atendimento.py`: espera pelos boxes
- `diagnostico.py`: árvore de componentes do carro
- `estoque.py`: produtos, lotes, perdas e estoque mínimo
- `ordem_servico.py`: OS abertas, com peças e serviços
- `pagamento.py`: fechamento da OS, pagamento e consumo

O `buscar` e o `remover` da `Lista` recebem uma função de teste, por exemplo `lambda veiculo: veiculo.placa == placa`. Por isso a mesma `Lista` guarda clientes, veículos, produtos e OS sem precisar de uma versão para cada um.

## Combinações de estruturas

### Duas filas no atendimento

Classe `Atendimento`, métodos `chegar`, `chamar` e `liberar_box`.

Carro de guincho entra na fila `guincho` e o resto entra na fila `normal`. O `chamar` olha primeiro a fila de guincho e só pega da normal quando ela está vazia. Quando um box fica livre, o `liberar_box` já devolve o próximo carro.

Enfileirar e desenfileirar custam O(1), e cada fila mantém a ordem de chegada do seu grupo. Se fosse uma fila só, todo guincho teria que ser encaixado depois do último guincho que já estava esperando, e isso obriga a percorrer a fila, O(n).

### Lista de produtos com uma fila de lotes em cada

Classes `Estoque` e `Produto`, métodos `comprar`, `baixar`, `descartar_vencidos`, `ajustar` e `verificar_minimo`.

Cada `Produto` tem uma `Fila` de lotes. O `comprar` coloca o lote novo no fim da fila, então o lote mais antigo sempre está na frente. O `baixar` procura o produto na lista, O(p) com p produtos, e vai tirando do primeiro lote. Se ele acabar, passa para o seguinte. O `descartar_vencidos` esvazia a fila de cada produto, joga os lotes vencidos na lista `perdas` e devolve os bons para uma fila nova, O(k) com k lotes. Pastilha, disco e outras peças que não vencem são compradas com validade `None` e nunca são descartadas.

Isso só funciona se as compras forem lançadas na ordem das datas, porque a fila respeita a ordem de cadastro.

Com todos os lotes misturados numa lista só, cada baixa teria que pular os lotes dos outros produtos e ainda comparar datas para achar o mais antigo. Com uma fila por produto, o mais antigo é o primeiro e pronto.

### Lista de clientes com uma lista de veículos em cada

Classes `CadastroClientes` e `Cliente`, métodos `cadastrar_cliente`, `buscar_cliente`, `remover_cliente`, `cadastrar_veiculo`, `buscar_veiculo` e `remover_veiculo`.

O `buscar_cliente` anda pela lista de clientes comparando o CPF, O(c). O `buscar_veiculo` passa por cada cliente e procura a placa dentro da lista de veículos dele, O(c + v), e devolve o cliente e o veículo juntos. Como os veículos ficam numa `Lista`, o cliente pode ir cadastrando carros novos sem limite.

Se os veículos ficassem numa lista própria, sem estar dentro do cliente, cada carro teria que guardar uma cópia do nome, do CPF e do telefone do dono. Quando o cliente trocasse de telefone, seria preciso corrigir carro por carro.

### Árvore de componentes

Classe `NoArvore`, métodos `adicionar_filho`, `exibir` e `buscar`. Em `diagnostico.py` estão o `criar_arvore`, que monta a hierarquia do enunciado, e o `marcar_defeito`.

Os filhos de cada nó ficam numa `Lista`, então um nó pode ter nenhum filho ou vários. Não é árvore binária. O `exibir` é recursivo e anda em pré-ordem: imprime o nó e depois cada filho com mais quatro espaços de recuo. Cada OS recebe a sua árvore, para o defeito marcado num carro não aparecer no diagnóstico de outro.

### OS e pagamento

O `OrdensServico` guarda as OS abertas numa `Lista`. Dentro de cada `OrdemServico` há uma lista de peças e outra de serviços, e as duas podem mudar enquanto a OS estiver aberta, por exemplo quando o cliente não autoriza um serviço.

O `fechar` da classe `Caixa` recusa a OS se o `concluir_remontagem` ainda não foi chamado. Antes de tirar qualquer peça do estoque ele confere se há quantidade para todas, para nunca ficar com metade da OS baixada. Cada lote usado gera um `Consumo` com cliente, placa, produto, lote, quantidade e valor. No fim o `fechar` cria o `Pagamento` e tira a OS da lista de abertas.
