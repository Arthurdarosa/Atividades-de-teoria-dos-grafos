import sys
import os
from collections import deque, defaultdict

def parse_graph_weighted(filename):
    if not os.path.exists(filename):
        print(f"Erro: Arquivo '{filename}' não encontrado.")
        sys.exit(1)
        
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        header_line = next(line for line in lines if line.startswith("*vertices"))
        num_vertices = int(header_line.split()[1])
        

        graph = defaultdict(list)
        capacity = defaultdict(lambda: defaultdict(int))
        
        mode = "vertices"
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith("#"): continue

            if line.startswith("*vertices"):
                mode = "vertices"
                continue
            elif line.startswith("*edges") or line.startswith("*arcs"):
                mode = "edges"
                continue
            
            if mode == "edges":
                parts = line.split()
                if not parts[0].isdigit(): continue
                
                u = int(parts[0])
                v = int(parts[1])
                w = float(parts[2]) if len(parts) > 2 else 1.0
                
                # Grafo dirigido e ponderado
                graph[u].append(v)
                graph[v].append(u) # Adiciona aresta reversa para o grafo residual
                capacity[u][v] = w

        return graph, capacity, num_vertices

    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        sys.exit(1)

# ALGORITMO EDMONDS-KARP
def bfs_path(graph, capacity, s, t, parent):
    visited = set()
    queue = deque([s])
    visited.add(s)
    parent[s] = -1
    
    while queue:
        u = queue.popleft()
        
        for v in graph[u]:
            # Se não visitado e tem capacidade residual > 0
            if v not in visited and capacity[u][v] > 0:
                parent[v] = u
                visited.add(v)
                queue.append(v)
                if v == t:
                    return True
    return False

def edmonds_karp(graph, capacity, s, t):
    max_flow = 0.0
    parent = {}
    
    # Enquanto houver caminho aumentante de s para t
    while bfs_path(graph, capacity, s, t, parent):
        path_flow = float('inf')
        v = t
        
        # Encontrar o fluxo gargalo do caminho
        while v != s:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v])
            v = u
            
        # Atualizar capacidades residuais
        v = t
        while v != s:
            u = parent[v]
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow
            v = u
            
        max_flow += path_flow
        
    return max_flow

def main():
    if len(sys.argv) < 4:
        print("Uso: python3 A3_1.py <arquivo_grafo> <s_origem> <t_destino>")
        sys.exit(1)

    filename = sys.argv[1]
    s = int(sys.argv[2])
    t = int(sys.argv[3])
    
    graph, capacity, num_vertices = parse_graph_weighted(filename)
    
    # Verifica se vértices existem
    if s > num_vertices or t > num_vertices:
        print(f"Erro: Vértices {s} ou {t} fora do intervalo (1-{num_vertices})")
        return

    result = edmonds_karp(graph, capacity, s, t)
    
    if result.is_integer():
        print(int(result))
    else:
        print(result)

if __name__ == "__main__":
    main()