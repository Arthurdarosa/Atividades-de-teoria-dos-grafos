import sys
import os
from collections import defaultdict
class Graph:

    def __init__(self, num_vertices):
        self.num_vertices = num_vertices 
        self.adj = defaultdict(list)

    def add_edge(self, u, v, weight=1.0):
        self.adj[u].append(v)

    def get_transpose(self):
        g_t = Graph(self.num_vertices)
        for u in self.adj:
            for v in self.adj[u]:
                g_t.add_edge(v, u)
        return g_t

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
                    if "*arcs" in line or "*edges" in line: # Segurança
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
                    
                    g.add_edge(u, v)

            except (ValueError, IndexError) as e:
                print(f"Aviso: Ignorando linha mal formatada: '{line}' ({e})")
                continue

        return g, labels, num_vertices

    except Exception as e:
        print(f"Erro crítico ao ler o arquivo '{filename}': {e}")
        sys.exit(1)


def find_sccs(graph, num_vertices):
    """
    Encontra e retorna as Componentes Fortemente Conexas (SCCs) 
    usando o Algoritmo de Kosaraju.
    """
    
    stack = []
    # Usamos um set para visited para eficiência (O(1) em média)
    visited = set()

    def dfs_pass1_fill_order(u):

        visited.add(u)
        for v in graph.adj[u]: 
            if v not in visited:
                dfs_pass1_fill_order(v)
        stack.append(u)

    def dfs_pass2_collect_component(u, g_transpose, current_component):

        visited.add(u)
        current_component.append(u)
        for v in g_transpose.adj[u]:
            if v not in visited:
                dfs_pass2_collect_component(v, g_transpose, current_component)


    for i in range(1, num_vertices + 1):
        if i not in visited:
            dfs_pass1_fill_order(i)
            
    # Passo 2: Obter o grafo transposto
    g_transpose = graph.get_transpose()

    # Limpar 'visited' para a segunda passagem
    visited.clear()
    
    all_sccs = []
    
    # Passo 3: Processar a pilha e coletar componentes
    while stack:
        u = stack.pop()
        if u not in visited:
            current_component = []
            dfs_pass2_collect_component(u, g_transpose, current_component)
            all_sccs.append(current_component)
            
    return all_sccs

def main():
    if len(sys.argv) < 2:
        print("Erro: Forneça o nome do arquivo do grafo como argumento.")
        print("Uso: python3 A2_1.py <arquivo_grafo>")
        sys.exit(1) 

    filename = sys.argv[1]
    

    graph, labels, num_vertices = parse_graph_file(filename)

    sccs = find_sccs(graph, num_vertices)
    
    for component in sccs:
        if component: # Ignora componentes vazias, se houver
            component.sort() 
            print(','.join(map(str, component)))

if __name__ == "__main__":
    main()