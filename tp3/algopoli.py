#!/usr/bin/python3
import grafo
import bibliografos
import sys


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
def imprimirLista(lista):
    for idx, v in enumerate(lista):
        if v is not None:
            print (f"{v}", end="")
            if idx<len(lista)-1:
                print(", ", end="")
            if idx == len(lista)-1:
                print("\n")

def minSeg(grafo, origen, destino, imprimir = True):
    _, camino = bibliografos.bfs(grafo, origen, destino)
    if len(camino) == 0:
        print("Seguimiento imposible")
    if camino and imprimir:
        imprimirCaminos(camino)
    return camino

def masImportantes(grafo, cant, imprimir = True):
    rankings = bibliografos.pageRank(grafo)
    res = sorted(rankings, key=rankings.get, reverse = True)[:cant]
    if res is not None and imprimir is True:
        imprimirLista(res)
    return res

def persecucionRapida(grafo, lista, k):
    encubiertos = lista.split(",")
    objetivos = masImportantes(grafo, k, False)
    caminos = []
    ranking= {v:i for i, v in enumerate(objetivos)}
    for detective in encubiertos:
        for delincuente in objetivos:
            cam = minSeg(grafo, detective, delincuente, False)
            if cam is not None:
                 caminos.append(cam)
    imprimirCaminos(min(caminos, key=lambda l: (len(l), ranking[l[-1]])))
    return caminos

def comunidades(grafo, n):
    res = bibliografos.labelPropagation(grafo)
    for idx, comunidad in enumerate(res):
        if len(comunidad)>= n:
            print(f"Comunidad {idx}: {comunidad}", end=" ")
    print("\n")    
    return res   


def divulgar(grafo, origen, distancia):
    res = bibliografos.bfsAcotado(grafo, origen, distancia)
    if res is not None:
        imprimirLista(res)
    return res

def minCiclo(grafo, origen):
    res = bibliografos.cicloMasCorto(grafo, origen)
    if res is not None:
        imprimirCaminos(res)
    return res

def compFConexas(grafo):
    res = bibliografos.cfc(grafo)
    if res is not None:
        for idx, v in enumerate(res):
           print(f"CFC {idx+1}: {v}", end=" ") 
        print("\n")
    return res


def main():
    if len(sys.argv) !=2:
        sys.exit("Se debe llamar al programa con UN archivo a cargar")
    try:
        g = cargarGrafo(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Archivo no encontrado")

    for comando in sys.stdin:
        comando = comando.strip()
        if not comando:
            continue
        partes = comando.split()
        orden, args = partes[0], partes[1:]
        if orden == "min_seguimientos":
            minSeg(g, args[0], args[1])
        elif orden == "mas_imp":
            masImportantes(g, int(args[0]))
        elif orden == "persecucion":
            persecucionRapida(g, args[0], int(args[1]))
        elif orden == "comunidades":
            comunidades(g, int(args[0]))
        elif orden == "divulgar":
            divulgar(g, args[0], int(args[1]))
        elif orden == "divulgar_ciclo":
            minCiclo(g, args[0])
        elif orden == "cfc":
            compFConexas(g)
        else:
            sys.exit("Error de comando")


if __name__ == "__main__":
    main()