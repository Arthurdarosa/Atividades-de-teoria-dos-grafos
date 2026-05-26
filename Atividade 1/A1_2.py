import sys
from collections import deque
from A1_1 import Grafo

def bfs(grafo, s):
    niveis = {} 
    distancia = {v: -1 for v in grafo.adj.keys()} 
    
    fila = deque([s])
    distancia[s] = 0
    
    while fila:
        u = fila.popleft()
        
        nivel_atual = distancia[u]
        if nivel_atual not in niveis:
            niveis[nivel_atual] = []
        niveis[nivel_atual].append(u)

        for v in sorted(grafo.vizinhos(u)): 
            if distancia[v] == -1:
                distancia[v] = nivel_atual + 1
                fila.append(v)
    
    return niveis

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 A1_2.py <arquivo_grafo> <vertice_inicial>")
        sys.exit(1)

    arquivo_grafo = sys.argv[1]
    vertice_inicial = int(sys.argv[2])

    g = Grafo(arquivo_grafo)

    try:
        resultado_bfs = bfs(g, vertice_inicial)
        
        for nivel in sorted(resultado_bfs.keys()):
            vertices_str = ",".join(map(str, sorted(resultado_bfs[nivel])))
            print(f"{nivel}: {vertices_str}")

    except ValueError as e:
        print(f"Erro: {e}")
    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo_grafo}' não encontrado.")