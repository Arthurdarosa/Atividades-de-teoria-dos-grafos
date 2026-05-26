import sys
import os
from collections import defaultdict

class UnionFind:

    def __init__(self, num_vertices):
        self.parent = list(range(num_vertices + 1))
        self.rank = [0] * (num_vertices + 1)

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        
        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            return True # Retorna True se a união foi realizada
        return False # Retorna False se já estavam no mesmo conjunto


class Graph:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices 
        self.adj = defaultdict(list)
        self.edge_list = []

    def add_edge(self, u, v, weight=1.0):

        self.adj[u].append((v, weight))
        self.adj[v].append((u, weight))
        
        self.edge_list.append((weight, u, v))
        
    def get_all_edges(self):

        return self.edge_list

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
                    label = parts[1].strip('"') if len(parts) > 1 else str(vertex_id)
                    labels[vertex_id] = label
                
                elif mode == "edges":
                    parts = line.split()
                    if not parts[0].isdigit():
                        continue
                        
                    u = int(parts[0])
                    v = int(parts[1])
                    weight = 1.0 # Padrão
                    
                    if len(parts) > 2:
                        weight = float(parts[2])
                    
                    g.add_edge(u, v, weight)

            except (ValueError, IndexError) as e:
                if str(e) == "could not convert string to float: ''":
                    print(f"Aviso: Ignorando linha de aresta mal formatada (espaços extras?): '{line}'")
                elif str(e) == "invalid literal for int() with base 10: ''":
                     print(f"Aviso: Ignorando linha de vértice mal formatada (espaços extras?): '{line}'")
                else:
                    print(f"Aviso: Ignorando linha mal formatada: '{line}' ({e})")
                continue

        return g, labels, num_vertices

    except Exception as e:
        print(f"Erro crítico ao ler o arquivo '{filename}': {e}")
        sys.exit(1)

def kruskal_mst(graph, num_vertices):
    all_edges = graph.get_all_edges()
    
    all_edges.sort()
    
    dsu = UnionFind(num_vertices)
    
    mst_weight = 0.0
    mst_edges = []
    
    for weight, u, v in all_edges:
        if dsu.union(u, v):
            mst_weight += weight
            mst_edges.append(f"{u}-{v}")
            
    return mst_weight, mst_edges

def main():
    if len(sys.argv) < 2:
        print("Erro: Forneça o nome do arquivo do grafo como argumento.")
        print("Uso: python3 A2_3.py <arquivo_grafo>")
        sys.exit(1)

    filename = sys.argv[1]
    
    graph, labels, num_vertices = parse_graph_file(filename)
    
    total_weight, mst_edges = kruskal_mst(graph, num_vertices)
    
    print(f"{total_weight:.1f}")
    
    print(','.join(mst_edges))

if __name__ == "__main__":
    main()