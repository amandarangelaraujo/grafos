def main():
    from graph import Graph
    from depth_first_search import DepthFirstSearch
    import sys



    #ENTRADA COM UM ARQUIVO
    g = Graph(arquivo="arquivosTeste/TinyG.txt")
    print(f"Número de vértices: {g.V}")
    
    search = DepthFirstSearch(g, 0)
    for v in range(g.V):
        if search.marked[v] == True:
            print(str(v) + " ")

    if search.count == g.V:
        print("connected")
    else:
        print("not connected")

if __name__ == "__main__":
    main()