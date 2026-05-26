import sys
import heapq
import math
from A1_1 import Grafo

def dijkstra(grafo, s):
    dist = {v: math.inf for v in grafo.adj.keys()}
    pred = {v: None for v in grafo.adj.keys()}
    dist[s] = 0
    
    # Fila de prioridade (distancia, vertice)
    pq = [(0, s)]
    
    while pq:
        d, u = heapq.heappop(pq)
        
        # Otimização: se já encontramos um caminho mais curto, ignoramos
        if d > dist[u]:
            continue
            
        for v in sorted(grafo.vizinhos(u)): 
            peso_uv = grafo.peso(u, v)
            if dist[u] + peso_uv < dist[v]:
                dist[v] = dist[u] + peso_uv
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))
                
    return dist, pred

def reconstruir_caminho(pred, s, t):
    caminho = []
    atual = t
    if pred[t] is None and t != s:
        return []
        
    while atual is not None:
        caminho.append(atual)
        atual = pred[atual]
    
    caminho.reverse()
    
    if caminho and caminho[0] == s:
        return caminho
    else:
        return []

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 A1_4.py <arquivo_grafo> <vertice_inicial>")
        sys.exit(1)

    arquivo_grafo = sys.argv[1]
    vertice_inicial = int(sys.argv[2])

    g = Grafo(arquivo_grafo)
    g._valida_vertice(vertice_inicial)
    
    dist, pred = dijkstra(g, vertice_inicial)
    
    vertices_ordenados = sorted(g.adj.keys())
    
    for v_destino in vertices_ordenados:
        caminho = reconstruir_caminho(pred, vertice_inicial, v_destino)
        caminho_str = ",".join(map(str, caminho))
        distancia = dist[v_destino]
        
        dist_formatada = int(distancia) if distancia != math.inf else "inf"
        
        print(f"{v_destino}: {caminho_str}; d={dist_formatada}")