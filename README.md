# Trabalhos Práticos de Grafos — INE5413

Projetos desenvolvidos para a disciplina de Grafos (INE5413) da Universidade Federal de Santa Catarina (UFSC), ministrada pelo professor Rafael de Santiago.

Os trabalhos foram implementados utilizando uma biblioteca própria de grafos desenvolvida ao longo da disciplina.

---

# Tecnologias Utilizadas

- Python 3
- Estruturas de dados para grafos
- Algoritmos clássicos de teoria dos grafos

---

# Estrutura do Projeto

## Atividade A1

Implementação da biblioteca base de grafos e algoritmos fundamentais.

### Funcionalidades

- Representação de grafos ponderados
- Busca em largura (BFS)
- Verificação de ciclo euleriano
- Algoritmo de Dijkstra/Bellman-Ford
- Algoritmo de Floyd-Warshall

### Conceitos Trabalhados

- Listas de adjacência
- Caminhos mínimos
- Percorrimento em grafos
- Ciclos em grafos
- Matrizes de distâncias

---

## Atividade A2

Implementação de algoritmos intermediários sobre grafos dirigidos e árvores geradoras mínimas.

### Funcionalidades

- Componentes fortemente conexas
- Ordenação topológica
- Árvore geradora mínima (Kruskal ou Prim)

### Conceitos Trabalhados

- DFS
- Grafos dirigidos
- DAGs
- Union-Find
- Árvores geradoras mínimas

---

## Atividade A3

Implementação de algoritmos avançados de grafos.

### Funcionalidades

- Fluxo máximo com Edmonds-Karp
- Emparelhamento máximo bipartido com Hopcroft-Karp
- Coloração mínima de vértices com algoritmo de Lawler

### Conceitos Trabalhados

- Fluxo em redes
- Grafos bipartidos
- Matching máximo
- Problema de coloração
- Programação dinâmica

---

# Formato dos Arquivos

Os programas utilizam arquivos `.net` seguindo o padrão:

```txt
*vertices n
1 Vertice_A
2 Vertice_B
...

*edges
1 2 3.0
2 3 5.0
```

Para grafos dirigidos:

```txt
*arcs
```

---

# Execução

Exemplo de execução:

```bash
python3 A1_2.py grafo.net 1
```

ou

```bash
python3 A3_1.py fluxo.net 1 6
```

---

# Objetivos do Projeto

- Desenvolver implementações próprias de algoritmos clássicos de grafos
- Trabalhar análise de complexidade
- Manipular estruturas como filas, pilhas, heaps e conjuntos disjuntos
- Aplicar teoria dos grafos em problemas computacionais reais

---

# Algoritmos Implementados

## Caminhos e Percorrimentos
- BFS
- Dijkstra
- Bellman-Ford
- Floyd-Warshall

## Estruturas e Propriedades
- Ciclo Euleriano
- Componentes Fortemente Conexas
- Ordenação Topológica
- Árvore Geradora Mínima

## Algoritmos Avançados
- Edmonds-Karp
- Hopcroft-Karp
- Lawler

---

# Disciplina

INE5413 — Grafos  
Universidade Federal de Santa Catarina (UFSC)

---

# Autor

Arthur Rosa dos Santos