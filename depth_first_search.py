from graph import Graph
class DepthFirstSearch:

    """
        Recebe um grafo G e um ponto de partida s
    """
    def __init__(self, G, s):
        #criar um vetor para os pontos que eu ja foi
        #criar um vetor para o caminho que eu percorri
        self.marked = [False for _ in range(G.V)]
        self.G = G
        self.count = 0 #Número de vértices conectados a S
        self.depthFirstSearch(self.G, s)

    
    def depthFirstSearch(self, G, v):
        self.__dfs__(G, v)
    
    def isPathTo(self, v):
        self.__validateVertex__(v)
        return self.marked[v] 
    
    #PRIVADOS

    def __dfs__(self, G, v):
        self.marked[v] = True
        self.count += 1 
        for i in G.adj[v]: #lista com os vértices adjacentes a v
            if not self.marked[i]:
                self.__dfs__(G, i)
            
    def __validateVertex__(self, v):
        if (v < 0 or v >= self.G.V):
            print("vértice"+str(v)+"quantidade"+str(self.G.V))
            raise ValueError("O índice não atende os parâmetros")
    
if __name__ == "__main__":
    g = Graph(arquivo="arquivosTeste/TinyG.txt")
    busca = DepthFirstSearch(g, 0)
    for v in range(g.V):
        if busca.marked[v]:
            print(str(v) + " ")
    if busca.count == g.V:
        print("connected")
    else:
        print("not connected")

