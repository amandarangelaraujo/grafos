from algs4.bag import Bag

class Graph:
   #V é a quantidade de vértices que esse grafo tem
   def __init__(self, v=None, arquivo=None):
      if arquivo:
         self._construir_do_arquivo(arquivo)
      else:
         self.V = v
         self.E = 0
         self.adj = {}
         for i in range(self.V):
            self.adj[i] = Bag()


   def _construir_do_arquivo(self, nome_arquivo):
      with open(nome_arquivo, 'r') as arquivo:
         self.V = int(arquivo.readline().strip())
         arquivo.readline()
         self.E = 0
         self.adj = {}
         for i in range(self.V):
            self.adj[i] = Bag()

         for linha in arquivo:
            linha = linha.strip()
            if linha:
                  v, w = linha.split(' ')
                  self.add_edge(v, w)

   def __str__(self):
      s = "%d vertices, %d edges\n" % (self.V, self.E)
      s += "\n".join("%d: %s" % (v, " ".join(str(w)
                                             for w in self.adj[v])) for v in range(self.V))
      return s


   #método para adicionar um vértice que tem uma conexão
   #Modificar permissão para não ser self loop.
   #Modificar permissão para nao permitir arestas paralelas
   def add_edge(self, v, w):
      v, w = int(v), int(w)
      #não pode loop
      edges = self.adj[v]
      if v != w:
         if w not in edges:
            self.adj[v].add(w)
            self.adj[w].add(v)
            self.E +=1

      else:
         raise Exception("Deu problema aqui")

   #Métodos que calcula o número de arestas presente em um vértice
   def degree(self, v):
      return self.adj[v].size()

   #Método que torna valor máximo de arestas em um vértice
   def max_degree(self):
      max_degree = 0
      for i in range(self.V):
         max_degree = max(max_degree, self.degree(i))
      return max_degree

   #Retorna o valor médio de grau no gráfo
   def avarage_degree(self):
      return (2 * self.E / self.V)

   #Método que retorna a quantidade de self loops de um grafo
   def number_of_self_loops(self):
      number_loops = 0
      for i in range (self.V):
         for w in self.adj[i]:
            if i == w:
               number_loops += 1
      return number_loops

   #Método que retornas os vértices adjacentes a V
   def adjacentes (self, v):
      return self.adj[v]

   #Getters
   def getter_v (self):
      return self.V

   def getter_e (self):
      return self.E

if __name__ == '__main__':
   # import sys
   # V = int(input("Digite o número de vértices: "))
   # E = int(input("Digite o número de arestas: "))
   # g = Graph(V)

   # for i in range(E):
   #    linha = input(f"Digite a aresta {i+1} (formato: v w): ")
   #    v, w = linha.split()
   #    g.add_edge(v, w)

   g = Graph(arquivo="arquivosTeste/TinyG.txt")
   print(g)

   # adjacentes = g.adjacentes(1)
   # print(g.max_degree())