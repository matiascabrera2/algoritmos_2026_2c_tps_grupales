class Grafo:

    def __init__(self, dirigido=True, vertices=[]):
        self.dirigido = dirigido
        self.vertices = {}
        self.vertEn = {}
        self.vertSal = {}
        for v in vertices:
            self.insertar(v)
        


    def insertar(self, vertice):
        if vertice not in self.vertices:
            self.vertices[vertice]={}
            self.vertSal[vertice] =set()
            self.vertEn[vertice] = set()


    def obteneraristas(self):
        resultado =[]
        visitados = set()
        for v in self.vertices:
            for w in self.adyacentes(v):
                if w not in visitados:
                    resultado.append((v, w))
            visitados.add(v)
        return resultado
    
    def obtenervertices(self):
        return self.vertices


    def insertarArista(self, origen, destino, peso=1):
        self.vertices[origen][destino] = peso
        self.vertSal[origen].add(destino)
        self.vertEn[destino].add(origen)
        if self.dirigido == False:
            self.vertices[destino][origen] = peso
            self.vertEn[origen].add(destino)
            self.vertSal[destino].add(origen)


    def hayvertice(self, vertice):
        return vertice in self.vertices

        
    def borrar(self, vertice):
        if not self.hayvertice(vertice):
            return
        
        for ady in self.adyacentes(vertice):
            self.borrarArista(vertice, ady)
        if self.dirigido == True:
            for v in self.vertices:
                if vertice in self.vertices[v]:
                    self.borrarArista(v, vertice)
        del self.vertices[vertice]
        return
    
    def borrarArista(self, origen, destino):
        del self.vertices[origen][destino]
        if self.dirigido == False:
            del self.vertices[destino][origen]

    def adyacentes(self, vertice):
        aux = [] 
        for ady in self.vertices[vertice]:
            aux.append(ady)
        return aux

    def entrantes(self, vertice):
        return self.vertEn[vertice]
    