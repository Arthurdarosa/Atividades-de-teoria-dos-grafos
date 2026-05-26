import sys
import os
from collections import defaultdict, deque


class Graph:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices 
        self.adj = defaultdict(list)
        
        self.in_degree = defaultdict(int)

    def add_edge(self, u, v, weight=1.0):
        if v not in self.adj[u]:
            self.adj[u].append(v)
            self.in_degree[v] += 1

def parse_graph_file(filename):

    if not os.path.exists(filename):
        print(f"Erro: Arquivo '{filename}' não encontrado.")
        sys.exit(1)
        
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        header_line = next(line for line in lines if line.startswith("*vertices"))
        num_vertices = int(header_line.split()[1])
        
        g = Graph(num_vertices)
        
        labels = {}
        mode = "vertices"
        
        for line in lines:
            line = line.strip()
            if not line:
                continue

            if line.startswith("*vertices"):
                mode = "vertices"
                continue
            elif line.startswith("*edges") or line.startswith("*arcs"):
                mode = "edges"
                continue
            
            if line.startswith("#"):
                continue

            try:
                if mode == "vertices":
                    if "*arcs" in line or "*edges" in line:
                         mode = "edges"
                         continue
                    parts = line.split(maxsplit=1)
                    if not parts[0].isdigit():
                        continue
                    vertex_id = int(parts[0])
                    label = parts[1].strip().strip('"') if len(parts) > 1 else str(vertex_id)
                    labels[vertex_id] = label
                
                elif mode == "edges":
                    parts = line.split()
                    if not parts[0].isdigit():
                        continue
                        
                    u = int(parts[0])
                    v = int(parts[1])
                    
                    g.add_edge(u, v)

            except (ValueError, IndexError) as e:
                print(f"Aviso: Ignorando linha mal formatada: '{line}' ({e})")
                continue

        for i in range(1, num_vertices + 1):
            if i not in labels:
                labels[i] = str(i)

        return g, labels, num_vertices

    except Exception as e:
        print(f"Erro crítico ao ler o arquivo '{filename}': {e}")
        sys.exit(1)

def topological_sort_kahn(graph, labels, num_vertices):

    queue = deque()
    
    in_degree = defaultdict(int, graph.in_degree)

    top_order_ids = []

    for i in range(1, num_vertices + 1):
        if in_degree[i] == 0:
            queue.append(i)
            
    while queue:
        u = queue.popleft()
        
        top_order_ids.append(u)
        
        for v in graph.adj[u]:
            in_degree[v] -= 1
            
            if in_degree[v] == 0:
                queue.append(v)
                
    if len(top_order_ids) != num_vertices:
        print("Aviso: O grafo contém um ciclo. Ordenação topológica não é única ou completa.", file=sys.stderr)

    top_order_labels = [labels.get(vertex_id, str(vertex_id)) for vertex_id in top_order_ids]
    
    return top_order_labels


def main():
    if len(sys.argv) < 2:
        print("Erro: Forneça o nome do arquivo do grafo como argumento.")
        print("Uso: python3 A2_2.py <arquivo_grafo>")
        sys.exit(1)

    filename = sys.argv[1]
    
    graph, labels, num_vertices = parse_graph_file(filename)
    
    sorted_labels = topological_sort_kahn(graph, labels, num_vertices)
    
    if sorted_labels:
        print(' , '.join(sorted_labels))

if __name__ == "__main__":
    main()