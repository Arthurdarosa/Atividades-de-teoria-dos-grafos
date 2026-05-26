import math

class Grafo:

    def __init__(self, arquivo=None):
        self.adj = {}
        self.rotulos = {}
        self._num_vertices = 0
        self._num_arestas = 0
        if arquivo:
            self.ler(arquivo)

    def qtdVertices(self):
        return self._num_vertices

    def qtdArestas(self):
        return self._num_arestas

    def grau(self, v):
        self._valida_vertice(v)
        return len(self.adj.get(v, {}))

    def rotulo(self, v):
        self._valida_vertice(v)
        return self.rotulos.get(v)

    def vizinhos(self, v):
        self._valida_vertice(v)
        # Retorna as chaves do dicionário de vizinhos
        return list(self.adj.get(v, {}).keys())

    def haAresta(self, u, v):
        self._valida_vertice(u)
        self._valida_vertice(v)
        return v in self.adj.get(u, {})

    def peso(self, u, v):
        self._valida_vertice(u)
        self._valida_vertice(v)
        return self.adj.get(u, {}).get(v, math.inf)

    def ler(self, nome_arquivo):
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            # Leitura dos vértices
            line = f.readline().strip()
            if line.startswith("*vertices"):
                self._num_vertices = int(line.split()[1])
            
            for _ in range(self._num_vertices):
                line = f.readline().strip()
                parts = line.split(maxsplit=1)
                v_idx = int(parts[0])
                v_rotulo = parts[1].strip('"')
                self.rotulos[v_idx] = v_rotulo
                self.adj[v_idx] = {}

            # Leitura das arestas
            line = f.readline().strip()
            if line.startswith("*edges"):
                for line in f:
                    parts = line.strip().split()
                    if len(parts) == 3:
                        u, v, w = int(parts[0]), int(parts[1]), float(parts[2])
                        # Adiciona aresta para grafo não-dirigido
                        if v not in self.adj[u]:
                           self.adj[u][v] = w
                           self.adj[v][u] = w
                           self._num_arestas += 1

    def _valida_vertice(self, v):
        if v not in self.adj:
            raise ValueError(f"Vértice {v} não existe no grafo.")