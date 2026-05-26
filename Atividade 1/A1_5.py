import sys
import math
from A1_1 import Grafo

def floyd_warshall(grafo):
    vertices = sorted(grafo.adj.keys())
    n = len(vertices)
    # Mapeamento de índice de vértice para índice de matriz (0 a n-1) para facilitar
    v_map = {v: i for i, v in enumerate(vertices)}
    
    dist = [[math.inf] * n for _ in range(n)]
    
    for u_idx, u in enumerate(vertices):
        dist[u_idx][u_idx] = 0
        for v, w in grafo.adj[u].items():
            v_idx = v_map[v]
            dist[u_idx][v_idx] = w
            
    # Algoritmo de Floyd-Warshall
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    return dist, vertices

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 A1_5.py <arquivo_grafo>")
        sys.exit(1)
        
    arquivo_grafo = sys.argv[1]
    g = Grafo(arquivo_grafo)
    
    distancias, vertices = floyd_warshall(g)
    
    for i, v_origem in enumerate(vertices):
        dist_formatada = [int(d) if d != math.inf else d for d in distancias[i]]
        distancias_str = ",".join(map(str, dist_formatada))
        print(f"{v_origem}:{distancias_str}")