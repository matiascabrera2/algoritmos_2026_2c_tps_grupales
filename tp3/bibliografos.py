from grafo import Grafo
from collections import deque
import math
import random
from collections import Counter

class contador:
    def __init__(self):
        self.valor = 0

    def obtenerValor(self):
        return self.valor
    def aumentar(self):
        self.valor+=1
def camino(padres, corte):
    camino = []
    while corte is not None:
        camino.append(corte)
        corte = padres[corte]
    camino.reverse()
    return camino
def bfs(grafo, origen, corte = None):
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
        v = cola.popleft()
        resultado.append(v)
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados[w] = True
                padres[w] = v
                orden[w] = orden[v]+1
                cola.append(w)
            if w == corte and w is not None:
                return orden, camino(padres, corte)
    if corte is not None and corte not in padres:
        return orden, []
    return orden, camino(padres, corte)

def bfsAcotado (grafo, vertice, grado):
    lista, _ = bfs(grafo, vertice)
    resultado = []
    for v in lista:
        if lista[v] <= grado and lista[v] != 0:
            resultado.append(v)
    
    return resultado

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


def cicloMasCorto(grafo, origen):
    visitado = set()
    visitado.add(origen)
    padre = {}
    cola = deque()
    cola.append(origen)
    padre[origen] = None
    orden =  {}
    orden[origen] = 0
    
    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitado:
                visitado.add(w)
                padre[w] = v
                cola.append(w)
                orden[w] = orden[v]+1

            if w == origen and v != padre[w]:
                resultado = []
                resultado.append(w)
                k = v
                while k is not None:
                    resultado.append(k)
                    k = padre[k]
                resultado.reverse()
                return resultado
                
def cfc(grafo):
    resultado = []
    visitados = set()
    for v in grafo.vertices:
        if v not in visitados:
            dfs_cfc(grafo, v, visitados, {}, {}, deque(), set(), resultado, contador())
    return resultado
            
    
def dfs_cfc(grafo, origen, visitados, orden, bajo, pila, apilados, cfcs , contador):
    orden[origen] = bajo[origen] = contador.obtenerValor()
    contador.aumentar()
    visitados.add(origen)
    pila.append(origen)
    apilados.add(origen)
    for w in grafo.adyacentes(origen):
        if w not in visitados:
            dfs_cfc(grafo, w, visitados, orden, bajo, pila, apilados, cfcs, contador)
        if w in apilados:
            bajo[origen] = min(bajo[origen], bajo[w])

    if orden[origen] == bajo[origen]:
        nueva_cfc = []
        while True:
            w = pila.pop()
            nueva_cfc.append(w)
            if w == origen:
                break
        cfcs.append(nueva_cfc)

def grados(grafo):
    grados = {}
    for v in grafo.obtenervertices():
        grados[v] = len(grafo.adyacentes(v))
    return grados

def gradosEntrada(grafo):
    grados = {}
    for v in grafo:
        grados[v] = 0
    
    for v in grafo:
        for w in grafo.adyacentes(v):
            grados[w] += 1
    return grados


def pageRank(grafo):
    n = len(grafo.obtenervertices())
    d = 0.85
    tolerancia = 1.0e-10
    gradosalida = grados(grafo)
    w = {u: 1/n for u in grafo.obtenervertices()}
    v = pageRankPaso(grafo, w, d, gradosalida)
    while math.sqrt(sum((w[u] - v[u]) ** 2 for u in grafo.obtenervertices())) >= tolerancia:
        w = v
        v = pageRankPaso(grafo, w, d, gradosalida)
    return v

def pageRankPaso(grafo, w, d, grados):
    n = len(w)
    sobras = sum(w[v] for v in w if grados[v] == 0)/n
    nuevo = {}
    for i in w:
        siguiente = sum(w[j] / grados[j] for j in grafo.entrantes(i))
        nuevo[i] = d*(siguiente + sobras) + (1-d)/n
    return nuevo


def labelPropagation (grafo, maxIter = 100):
    vertices = list(grafo.obtenervertices())
    label = {v: v for v in vertices}
    for _ in range (maxIter):
        random.shuffle(vertices)
        flag = False

        for v in vertices:
            ady = grafo.adyacentes(v)
            if not ady:
                continue

            contador = Counter(label[u] for u in ady)
            mejor = max(contador.values())
            elegidos= [lbl for lbl, c in contador.items() if c == mejor]
            if label[v] in elegidos:
                continue
            label[v] = random.choice(elegidos)
            flag = True
        if not flag:
            break
    comunidades = {}
    for v, lbl in label.items():
        comunidades.setdefault(lbl, set()).add(v)
    return list(comunidades.values())