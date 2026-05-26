import sys
import os
from collections import deque

def parse_graph_bipartite(filename):
    if not os.path.exists(filename):
        sys.exit(1)
    
    adj = {} 
    num_vertices = 0
    
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    header = next(l for l in lines if l.startswith("*vertices"))
    num_vertices = int(header.split()[1])
    
    for i in range(1, num_vertices + 1):
        adj[i] = []
        
    mode = ""
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("*vertices"): mode = "vertices"; continue
        if line.startswith("*edges") or line.startswith("*arcs"): mode = "edges"; continue
        
        if mode == "edges":
            parts = line.split()
            u, v = int(parts[0]), int(parts[1])
            adj[u].append(v)
            adj[v].append(u) # Não-dirigido
            
    return adj, num_vertices

# ALGORITMO HOPCROFT-KARP
class HopcroftKarp:
    def __init__(self, adj, num_vertices):
        self.adj = adj
        self.n = num_vertices
        
        self.limit_u = self.n // 2
        
        # pair_u[u] armazena o par de u (se u in U)
        # pair_v[v] armazena o par de v (se v in V)
        # dist[u] armazena a distância no BFS
        self.pair_u = {i: 0 for i in range(1, self.limit_u + 1)}
        self.pair_v = {i: 0 for i in range(self.limit_u + 1, self.n + 1)}
        self.dist = {}

    def bfs(self):
        queue = deque()
        for u in range(1, self.limit_u + 1):
            if self.pair_u[u] == 0:
                self.dist[u] = 0
                queue.append(u)
            else:
                self.dist[u] = float('inf')
        
        self.dist[0] = float('inf')
        
        while queue:
            u = queue.popleft()
            if self.dist[u] < self.dist[0]:
                for v in self.adj[u]:
                    # Verifica se v está na segunda partição (segurança)
                    if v <= self.limit_u: continue 
                    
                    if self.dist[self.pair_v[v]] == float('inf'):
                        self.dist[self.pair_v[v]] = self.dist[u] + 1
                        queue.append(self.pair_v[v])
        
        return self.dist[0] != float('inf')

    def dfs(self, u):
        if u != 0:
            for v in self.adj[u]:
                if v <= self.limit_u: continue
                
                if self.dist[self.pair_v[v]] == self.dist[u] + 1:
                    if self.dfs(self.pair_v[v]):
                        self.pair_v[v] = u
                        self.pair_u[u] = v
                        return True
            self.dist[u] = float('inf')
            return False
        return True

    def run(self):
        matching = 0
        while self.bfs():
            for u in range(1, self.limit_u + 1):
                if self.pair_u[u] == 0:
                    if self.dfs(u):
                        matching += 1
        return matching, self.pair_u

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_2.py <arquivo_grafo>")
        sys.exit(1)
        
    filename = sys.argv[1]
    adj, num_vertices = parse_graph_bipartite(filename)
    
    hk = HopcroftKarp(adj, num_vertices)
    count, pairs = hk.run()
    
    print(count)
    
    edges_out = []
    for u in range(1, hk.limit_u + 1):
        if pairs[u] != 0:
            edges_out.append(f"{u}-{pairs[u]}")
            
    print(", ".join(edges_out))

if __name__ == "__main__":
    main()