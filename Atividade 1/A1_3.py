import sys
from A1_1 import Grafo

def encontrar_ciclo_euleriano(grafo):
    # 1. Verificar se todos os vértices têm grau par
    for v in grafo.adj.keys():
        if grafo.grau(v) % 2 != 0:
            return None, "0" # Condição para ciclo euleriano não atendida

    # Criar uma cópia da lista de adjacências para poder remover arestas
    adj_copia = {u: grafo.vizinhos(u) for u in grafo.adj.keys()}
    
    # Encontrar um vértice inicial com grau > 0
    vertice_inicial = None
    for v in grafo.adj.keys():
        if grafo.grau(v) > 0:
            vertice_inicial = v
            break
    if vertice_inicial is None: 
        return [], "1"

    pilha = [vertice_inicial]
    ciclo = []
    
    while pilha:
        u = pilha[-1]
        if adj_copia[u]:
            v = adj_copia[u].pop(0)
            adj_copia[v].remove(u) 
            pilha.append(v)
        else:
            ciclo.append(pilha.pop())
            
    ciclo.reverse()
    
    # 2. Verificar se o grafo é conexo (se todas as arestas foram visitadas)
    if (len(ciclo) - 1) != grafo.qtdArestas() and grafo.qtdArestas() > 0:
        return None, "0" 

    return ciclo, "1"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 A1_3.py <arquivo_grafo>")
        sys.exit(1)

    arquivo_grafo = sys.argv[1]
    g = Grafo(arquivo_grafo)

    ciclo, status = encontrar_ciclo_euleriano(g)

    print(status)
    if status == "1" and ciclo:
        print(",".join(map(str, ciclo)))