from grafo import Grafo
from collections import deque


def bfs(grafo, origen   ):
    padres = {}
    cola = deque()
    orden = {}
    visitados = {}
    visitados[origen] = True
    padres[origen] = None
    orden[origen] = 0
    cola.append(origen)
    resultado = []
    while cola:
        v = cola.pop()
        resultado.append(v)
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados[w] = True
                padres[w] = v
                orden[w] = orden[v]+1
                cola.append(w)
        
    
    return padres, orden, resultado

def dfs(grafo, origen):
    padre = {}
    visitado =set()
    orden = {}
    padre[origen] = None
    orden[origen] =0 
    visitado.add(origen)
    recursionDFS(grafo, origen, visitado, padre, orden)
    return padre, orden



def recursionDFS(grafo, origen, visitado, padre, orden):
    for w in grafo.adyacentes(origen):
        if w not in visitado:
            visitado.add(w)
            padre[w] = origen
            orden[w] = orden[origen]+1
            recursionDFS(grafo, w, visitado, padre, orden)