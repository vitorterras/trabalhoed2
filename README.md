# Índice Remissivo com Árvore AVL

## Introdução

A atividade pede para construir um índice remissivo de um texto longo, que é basicamente uma lista de todas as palavras do documento com as linhas em que elas aparecem, em ordem alfabética.

Para o texto de origem (`texto_origem.txt`), utilizamos a íntegra do **Canto I de "Os Lusíadas"**, de Luís Vaz de Camões. É um texto literário rico em vocabulário e sem linhas vazias, perfeito para testar um bom volume de carga na nossa estrutura de dados (temos mais de 5.000 palavras ao todo!).

A estrutura que escolhi foi a **árvore AVL** porque ela é uma árvore binária de busca que se balanceia sozinha. Cada nó (`NO`) guarda uma palavra (`info`) e uma lista com as linhas onde ela aparece. O balanceamento é feito automaticamente com rotações sempre que a árvore fica desequilibrada depois de uma inserção ou remoção.

Para montar o índice, o programa lê o arquivo `.txt` linha por linha. Cada linha é separada em palavras usando expressão regular (que descarta pontuação automaticamente), e cada palavra é convertida para minúsculo antes de ser inserida na árvore junto com o número da linha. Se a palavra já existe no nó, apenas adiciona o número da linha na lista, sem repetir.

---

## Documentação do Código

### `no.py` — Classe NO

Guarda as informações de cada nó da árvore:

- `info`: a palavra
- `linhas`: lista com os números de linha onde a palavra aparece
- `esq` / `dir`: filhos esquerdo e direito
- `altura`: altura do nó (para calcular balanceamento)

---

### `avl.py` — Classe AVL

**Métodos privados auxiliares:**

| Método                               | O que faz                                                |
| ------------------------------------ | -------------------------------------------------------- |
| `__altura(no)`                       | Retorna a altura do nó ou -1 se for None                 |
| `__fatorBalanceamento(no)`           | Retorna `altura(esq) - altura(dir)` com sinal            |
| `__maior(x, y)`                      | Retorna o maior entre dois valores                       |
| `__RotacaoLL(A)`                     | Rotação simples à esquerda (filho esquerdo pesado)       |
| `__RotacaoRR(A)`                     | Rotação simples à direita (filho direito pesado)         |
| `__RotacaoLR(A)`                     | Rotação dupla LR (esq seguida de dir)                    |
| `__RotacaoRL(A)`                     | Rotação dupla RL (dir seguida de esq)                    |
| `__insereValor(atual, valor, linha)` | Insere recursivamente e balanceia                        |
| `__removeValor(atual, valor, linha)` | Remove recursivamente e balanceia                        |
| `__removeNo(atual)`                  | Faz a remoção do nó em si (0, 1 ou 2 filhos)             |
| `__procuraMenor(atual)`              | Acha o menor nó da subárvore (para remoção com 2 filhos) |
| `__emOrdem(raiz)`                    | Percorre a árvore em ordem e imprime                     |
| `__salvaEmOrdem(atual, f)`           | Percorre a árvore em ordem e salva no arquivo            |

**Métodos públicos:**

| Método                     | O que faz                                            |
| -------------------------- | ---------------------------------------------------- |
| `insere(valor, linha)`     | Insere a palavra e registra a linha                  |
| `busca(valor)`             | Busca iterativa, retorna True/False                  |
| `buscaNo(valor)`           | Busca e retorna o nó ou None                         |
| `remove(valor, linha)`     | Remove uma linha; remove o nó se ficar vazio         |
| `buscaPrefixo(prefixo)`    | Lista de palavras que começam com o prefixo          |
| `medidorEquilibrio(valor)` | Retorna 0, 1 ou -1 conforme ME da palavra            |
| `maisFrecuente()`          | Nó com mais linhas distintas                         |
| `emOrdem()`                | Imprime o índice completo no terminal                |
| `salvaIndice(arquivo)`     | Salva o índice em arquivo `.txt` com as estatísticas |

---

### `main.py` — Programa Principal

Carrega o `texto_origem.txt` com a função `carregaTexto`, monta a AVL e demonstra todas as operações:

1. Imprime o índice em ordem alfabética
2. Exibe estatísticas (total de palavras, distintas, descartadas, tempo, rotações)
3. Busca exata pela palavra `"brasil"`
4. Busca por prefixo `"bra"`
5. Calcula o medidor de equilíbrio de `"brasil"`
6. Exibe a palavra mais frequente
7. Remove `"brasil"` da linha 2 e confirma

---

## Exemplos de Uso

### Montagem do índice

**Entrada** (`texto_origem.txt`, primeira estrofe de Os Lusíadas):

```
As armas e os Barões assinalados
Que, da Ocidental praia Lusitana,
Por mares nunca de antes navegados
```

**Saída** (trecho do índice remissivo):

```
antes 3
armas 1,55,107,503,525,684
assinalados 1
barões 1
...
gama 95,345,667
```

---

### Busca por prefixo

```python
resultado = arvore.buscaPrefixo("lus")
# Saída: ['lusitana', 'lusitanas', 'lusitano', 'lusitanos', 'luso']
```

---

### Medidor de Equilíbrio

```python
resultado = arvore.medidorEquilibrio("gama")
# Imprime: "Medidor de equilibrio de 'gama': 1"
# Retorno: 1 (palavra existe com ME != 0)

resultado = arvore.medidorEquilibrio("xyz")
# Retorno: -1 (palavra não encontrada)
```

---

### Palavra mais frequente

```python
no = arvore.maisFrecuente()
# Saída: "Palavra mais frequente: 'que' aparece em 225 linhas."
```

---

### Remoção de linha específica

```python
arvore.remove("gama", 95)
# Remove apenas a linha 95 da palavra "gama"
# O nó só é deletado da árvore se a lista de linhas ficar vazia
```

---

### Estatísticas (rodando sobre `texto_origem.txt`)

```text
Numero total de palavras: 5295
Numero de palavras distintas: 1817
Total de palavras descartadas (repetidas): 3478
Tempo de construcao do indice usando arvore AVL: 0.032s.
Total de rotacoes executadas: 2940
```

---

## Problemas que apareceram e como foram resolvidos

### 1. Pontuação entrando no índice como parte da palavra

**Problema:** Ao separar as palavras da linha por espaço, palavras como `"Brasil,"` e `"texto."` ficavam diferentes de `"Brasil"` e `"texto"`. Isso criava entradas erradas e duplicadas no índice.

**Como resolvemos:** Usamos `re.split(r"[^a-zA-ZÀ-ÿ]+", linha)` no `carregaTexto`, que divide a linha em qualquer caractere que não seja letra. Assim, vírgulas, pontos, exclamações etc. viram delimitadores e não entram no índice. Também aplicamos `.lower().strip()` para normalizar.

---

### 2. A mesma linha aparecendo mais de uma vez para a mesma palavra

**Problema:** Se `"brasil"` aparecia duas vezes na mesma linha, o programa adicionava aquela linha duplicada na lista, o que estava errado conforme o enunciado.

**Como resolvemos:** No método `__insereValor`, antes de adicionar a linha fazemos `if linha not in atual.linhas`. Assim, cada número de linha aparece no máximo uma vez por palavra.

---

### 3. Rotação chamada com filho None causando erro

**Problema:** Ao tentar fazer `__RotacaoLL`, o código acessava `B.dir` sendo `B = A.esq`. Se `A.esq` fosse `None`, dava `AttributeError: 'NoneType' object has no attribute 'dir'`.

**Como resolvemos:** Mudamos a lógica de decisão da rotação. Em vez de consultar o `info` do filho (que pode ser None), passamos a usar o `__fatorBalanceamento` do próprio filho para decidir entre LL/LR ou RR/RL. Assim nunca acessamos um atributo de None.

---

### 4. Remoção removendo o nó inteiro quando devia só tirar a linha

**Problema:** Chamar `remove("brasil", 2)` tirava o nó inteiro da árvore em vez de só remover a linha 2.

**Como resolvemos:** O método `__removeValor` agora verifica se `linha` foi informada. Se sim, só remove essa linha da lista do nó. O nó só é excluído da árvore pelo `__removeNo` se a lista de linhas ficar completamente vazia, ou se `linha=None` (remoção total do nó).

---

### 5. A busca por prefixo não retornava em ordem alfabética

**Problema:** A função `buscaPrefixo` percorria a árvore e devolvia os resultados na ordem de visita, que não era necessariamente alfabética.

**Como resolvemos:** No `main.py`, ao exibir o resultado da busca por prefixo, chamamos `sorted(resultado)`, garantindo que a saída para o usuário esteja sempre em ordem alfabética.
