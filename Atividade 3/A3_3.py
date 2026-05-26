import sys
import os

def parse_graph_matrix(filename):
    if not os.path.exists(filename): sys.exit(1)
    
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    header = next(l for l in lines if l.startswith("*vertices"))
    num_vertices = int(header.split()[1])

    adj = [0] * num_vertices
    
    mode = ""
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("*vertices"): mode = "vertices"; continue
        if line.startswith("*edges") or line.startswith("*arcs"): mode = "edges"; continue
        
        if mode == "edges":
            parts = line.split()
            u, v = int(parts[0]), int(parts[1])
            # Converte 1-based para 0-based
            u -= 1
            v -= 1
            adj[u] |= (1 << v)
            adj[v] |= (1 << u)
            
    return adj, num_vertices

# ALGORITMO DE LAWLER 
def solve_lawler(adj, n):
    # dp[mask] = número mínimo de cores para colorir o subgrafo induzido por 'mask'
    # Inicializa com infinito
    dp = [float('inf')] * (1 << n)
    dp[0] = 0
    
    # Para reconstruir a solução: parent[mask] = (subset_removido, cor_atribuida)
    # Mas só precisamos saber qual conjunto independente I foi usado para chegar em 'mask'
    prev_state = [0] * (1 << n)
    
    # Verifica quais máscaras são conjuntos independentes
    is_independent = [False] * (1 << n)
    for mask in range(1 << n):
        is_indep = True
        # Verifica arestas dentro da máscara
        # Forma rápida: para cada nó i no mask, se adj[i] & mask != 0, tem aresta
        temp = mask
        while temp > 0:
            # Pega bit menos significativo
            i = (temp & -temp).bit_length() - 1
            if (adj[i] & mask) != 0:
                is_indep = False
                break
            temp &= ~(1 << i) # Remove o bit i
        
        if is_indep:
            dp[mask] = 1
            prev_state[mask] = 0 # Veio do conjunto vazio
            is_independent[mask] = True

    # DP Principal
    for mask in range(1, 1 << n):
        if dp[mask] == 1: continue 
        
        submask = mask
        best_val = float('inf')
        best_prev = -1
        
        v = (mask & -mask).bit_length() - 1
        
        curr = mask
        while curr > 0:
            if is_independent[curr]:
                if 1 + dp[mask ^ curr] < dp[mask]:
                    dp[mask] = 1 + dp[mask ^ curr]
                    prev_state[mask] = mask ^ curr
            curr = (curr - 1) & mask
            
    return dp, prev_state

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_3.py <arquivo_grafo>")
        sys.exit(1)
        
    filename = sys.argv[1]
    adj, n = parse_graph_matrix(filename)
    
    # Se N for muito grande, avisar (mas tentar rodar)
    if n > 20:
        # Lawler O(2.44^n) ou O(3^n) vai explodir.
        pass

    dp, prev_state = solve_lawler(adj, n)
    
    num_colors = dp[(1 << n) - 1]
    print(num_colors)
    
    # Reconstrução das cores
    colors = [0] * n
    curr_mask = (1 << n) - 1
    current_color = 1
    
    # Reconstrói de trás para frente
    while curr_mask > 0:
        next_mask = prev_state[curr_mask]
        independent_set = curr_mask ^ next_mask
        
        # Atribui current_color para todos os bits em independent_set
        temp = independent_set
        while temp > 0:
            idx = (temp & -temp).bit_length() - 1
            colors[idx] = current_color
            temp &= ~(1 << idx)
            
        current_color += 1
        curr_mask = next_mask
        
    # Formata saída: cor do vértice 1, cor do vértice 2...
    # Lembre que internamente usamos 0-based, mas a saída é sequencial
    print(", ".join(map(str, colors)))

if __name__ == "__main__":
    main()