import grafo
import bibliografos

def cargarGrafo(path):
    g = grafo.Grafo()
    with open(path, encoding="utf-8") as arch:
        for n, linea in enumerate(arch, start=1):
            linea = linea.rstrip("\n")
            if not linea:
                continue
            vertices = linea.split("\t")
            if len(vertices) != 2:
                print(f"Error en linea {n}, formato incorrecto")
                continue
            v, w = vertices
            g.insertar(v)
            g.insertar(w)
            g.insertarArista(v, w)
    return g

def imprimirCaminos(camino):
    for idx, v in enumerate(camino):
                if v is not None:
                    print (f"{v}", end="")
                    if idx < len(camino)-1:
                        print ("->", end="")
                    if idx == len(camino)-1:
                        print("\n")
    return


def minSeg(grafo, origen, destino):
    _, camino = bibliografos.bfs(grafo, origen, destino)
    if camino is not None:
        imprimirCaminos(camino)
    else: return None

def masImportantes(grafo, cant):
    rankings = bibliografos.pageRank(grafo)
    res = sorted(rankings, key=rankings.get(), reverse = True)[:cant]
    
    return res

def persecucionRapida(grafo, lista, k):
    objetivos = masImportantes(grafo, k)
    for encubierto in lista:
        for delincuente in objetivos:
            cam = minSeg(grafo, encubierto, delincuente)
            if cam is not None:
                 imprimirCaminos(cam)

    return

def comunidades(grafo, n):
    res = bibliografos.labelPropagation(grafo)
    for idx, comunidad in enumerate(res):
        if len(comunidad)>= n:
            print(f"Comunidad {idx}: {comunidad}", end=" ")
    print("\n")       


def divulgar(grafo, origen, distancia):
    res = bibliografos.bfsAcotado(grafo, origen, distancia)
    
    return res

def minCiclo(grafo, origen):
    res = bibliografos.cicloMasCorto(grafo, origen)
    if res is not None:
            imprimirCaminos(res)
    return

def compFConexas(grafo):
    res = bibliografos.cfc(grafo)
    if res is not None:
        for idx, v in enumerate(res):
           print(f"CFC {idx+1}: {v}", end=" ") 
        print("\n")
    return